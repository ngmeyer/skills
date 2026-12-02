#!/usr/bin/env python3
"""site_probe.py: a small raw-HTML crawler that produces evidence for an SEO audit.

It fetches what a non-rendering bot fetches (no JavaScript), so its view is the
floor every crawler gets. It reports facts and candidates; judging them is the
auditor's job. Python 3.8+, standard library only.

Usage:
  python3 site_probe.py https://example.com [--max-pages 200] [--delay 0.2]
                        [--out ./seo-probe] [--strategic URL_OR_PATH ...]

Writes OUT/pages.csv, OUT/links.csv, OUT/site.json and prints a summary.
Every count in the summary is computed from this run; rerun rather than reuse.
"""
import argparse
import csv
import gzip
import http.client
import io
import ipaddress
import json
import os
import random
import re
import socket
import ssl
import statistics
import string
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, urlunsplit

UA = "Mozilla/5.0 (compatible; seo-audit-probe/1.0)"
MAX_BYTES = 3_000_000
MAX_DECODED = 5_000_000
GENERIC_ANCHORS = {"click here", "here", "learn more", "read more", "more", "this", "link",
                   "see more", "find out more", "details", "view", "continue"}
TRACKING = re.compile(r"(^|[?&])(utm_[a-z]+|gclid|fbclid|msclkid)=", re.I)
# Tokens are grouped by what the bot does, because blocking each has a different cost.
BOTS = {
    "search": ["Googlebot", "Bingbot"],
    "ai_search": ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot"],
    "ai_user_fetch": ["ChatGPT-User", "Claude-User", "Perplexity-User"],
    "ai_training": ["GPTBot", "ClaudeBot", "Google-Extended", "CCBot"],
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)  # used only when a proxy carries the request


# Checking an address and then letting urllib resolve the name again leaves a gap: a hostile
# DNS server can answer the check with a public address and the connection with an internal
# one. So on a direct connection the probe connects to the exact address it checked. The
# hostname is still sent for the Host header, SNI and certificate verification.
class _PinnedHTTP(http.client.HTTPConnection):
    pin = None

    def connect(self):
        self.sock = socket.create_connection((self.pin, self.port), self.timeout)


class _PinnedHTTPS(http.client.HTTPSConnection):
    pin = None

    def connect(self):
        sock = socket.create_connection((self.pin, self.port), self.timeout)
        self.sock = _TLS.wrap_socket(sock, server_hostname=self.host)


_TLS = ssl.create_default_context()


def pinned_opener(addr):
    http_cls = type("PinnedHTTP", (_PinnedHTTP,), {"pin": addr})
    https_cls = type("PinnedHTTPS", (_PinnedHTTPS,), {"pin": addr})

    class H(urllib.request.HTTPHandler):
        def http_open(self, req):
            return self.do_open(http_cls, req)

    class HS(urllib.request.HTTPSHandler):
        def https_open(self, req):
            return self.do_open(https_cls, req)

    return urllib.request.build_opener(NoRedirect, urllib.request.ProxyHandler({}), H(), HS())


def via_proxy(url):
    """True when the environment routes this URL through a proxy. The proxy then resolves the
    name, so the local address check is advisory and the proxy's own egress rules are the guard."""
    s = urlsplit(url)
    return s.scheme in urllib.request.getproxies() and not urllib.request.proxy_bypass(s.hostname or "")
# Requests that claim to be a bot, to catch a CDN or firewall that blocks by user agent.
# A site that verifies bots by IP will refuse these too, so a refusal is a lead, not proof.
BOT_UAS = {
    "Googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "Bingbot": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "OAI-SearchBot": "Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)",
    "Claude-SearchBot": "Mozilla/5.0 (compatible; Claude-SearchBot/1.0)",
    "PerplexityBot": "Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
}
PAGINATED = re.compile(r"(/page/\d+/?$)|([?&](page|p|paged)=\d+)", re.I)


# The crawl only ever talks to the audited site. Everything the site tells us to fetch (a
# redirect, a sitemap entry, an image) is untrusted, so a URL is fetched only when it is
# http(s) and its host is on this list: the start host and its www twin, plus any --allow-host.
# Without this a hostile site could point the probe at file://, loopback or a metadata address.
# The host list is not enough: a start URL or --allow-host can itself be an IP, or resolve to
# one. Link-local and cloud-metadata addresses are never fetched. Loopback is allowed only
# when the start URL is loopback (the fixture). RFC1918 is allowed only when the start URL
# is already private, so a public hostname cannot be steered at an internal address.
ALLOWED_HOSTS = set()
START_KIND = "public"  # public | private | loopback | metadata
DELAY = 0.0
_METADATA = {
    ipaddress.ip_address("169.254.169.254"),
    ipaddress.ip_address("169.254.170.2"),
    ipaddress.ip_address("fd00:ec2::254"),
}
# RFC1918, CGNAT (some clouds), and IPv6 ULA. Broader than this (TEST-NET, benchmarking
# ranges) is not a useful SSRF target and can be what a resolver returns for reserved names.
_INTERNAL_V4 = (
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("100.64.0.0/10"),
)


def twins(netloc):
    netloc = netloc.lower()
    bare = netloc[4:] if netloc.startswith("www.") else netloc
    return {bare, "www." + bare}


def _ip(addr):
    a = ipaddress.ip_address(addr)
    if isinstance(a, ipaddress.IPv6Address) and a.ipv4_mapped:
        a = a.ipv4_mapped
    return a


def _is_metadata(addr):
    a = _ip(addr)
    return a in _METADATA or (a.version == 4 and a in ipaddress.ip_network("169.254.0.0/16"))


def _is_internal(addr):
    a = _ip(addr)
    if a.version == 6:
        if a.ipv4_mapped:
            return _is_internal(a.ipv4_mapped)
        return a.is_private and not a.is_loopback and not a.is_link_local
    return any(a in net for net in _INTERNAL_V4)


def host_addrs(host):
    infos = socket.getaddrinfo(host, None, proto=socket.IPPROTO_TCP)
    addrs, seen = [], set()
    for info in infos:
        ip = info[4][0]
        if ip not in seen:
            seen.add(ip)
            addrs.append(ip)
    return addrs


def classify_start(host):
    if not host:
        return "public"
    try:
        addrs = host_addrs(host)
    except socket.gaierror:
        return "public"
    kinds = set()
    for addr in addrs:
        a = _ip(addr)
        if _is_metadata(a) or a.is_link_local:
            kinds.add("metadata")
        elif a.is_loopback:
            kinds.add("loopback")
        elif _is_internal(a):
            kinds.add("private")
        else:
            kinds.add("public")
    if "metadata" in kinds:
        return "metadata"
    if "public" in kinds:
        return "public"
    if "private" in kinds:
        return "private"
    if "loopback" in kinds:
        return "loopback"
    return "public"


def addr_refusal(addr):
    a = _ip(addr)
    if _is_metadata(a) or a.is_link_local or a.is_multicast or a.is_unspecified:
        return "link-local or metadata"
    if a.is_loopback and START_KIND != "loopback":
        return "loopback"
    if _is_internal(a) and START_KIND not in ("private", "loopback"):
        return "private"
    return ""


def check(url):
    """Returns (why_refused, checked_addresses). One resolution; fetch() connects to its result."""
    s = urlsplit(url)
    if s.scheme.lower() not in ("http", "https"):
        return f"refused: scheme '{s.scheme}' is not http(s)", []
    if not s.netloc or s.netloc.lower() not in ALLOWED_HOSTS:
        return f"refused: host '{s.netloc}' is not the audited site", []
    if START_KIND == "metadata":
        return "refused: the start URL resolved to a link-local or metadata address", []
    host = s.hostname
    if not host:
        return f"refused: host '{s.netloc}' is not the audited site", []
    try:
        addrs = host_addrs(host)
    except socket.gaierror:
        return "", []  # fetch reports the DNS error
    if not addrs:
        return f"refused: host '{host}' did not resolve", []
    for addr in addrs:
        why = addr_refusal(addr)
        if why:
            return f"refused: host '{host}' resolved to a {why} address", []
    return "", addrs


def refused(url):
    return check(url)[0]


def is_html(content_type):
    ct = (content_type or "").lower()
    return "html" in ct or "xhtml" in ct


def gunzip(data):
    # Decompress gzip with a hard output cap, so a hostile page cannot inflate past MAX_DECODED.
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as g:
        out = bytearray()
        while True:
            chunk = g.read(65536)
            if not chunk:
                return bytes(out)
            out.extend(chunk)
            if len(out) > MAX_DECODED:
                raise ValueError("decompressed body exceeded cap")


def fetch(url, timeout=20, ua=UA):
    """One request, redirects not followed. Returns dict(status, headers, body, secs, error)."""
    why, addrs = check(url)
    if why:
        return {"status": 0, "headers": {}, "body": b"", "secs": 0.0, "error": why}
    # Direct connection: use the address just checked. Behind a proxy the proxy resolves.
    opener = OPENER if via_proxy(url) or not addrs else pinned_opener(addrs[0])
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html,*/*;q=0.8",
                                               "Accept-Encoding": "gzip"})
    t0 = time.monotonic()
    try:
        if DELAY:
            time.sleep(DELAY)
        with opener.open(req, timeout=timeout) as r:
            body = r.read(MAX_BYTES)
            wire = len(body)
            if (r.headers.get("Content-Encoding") or "").lower() == "gzip":
                try:
                    body = gunzip(body)
                except Exception:
                    pass
            return {"status": r.status, "headers": r.headers, "body": body, "wire_bytes": wire,
                    "secs": time.monotonic() - t0, "error": ""}
    except urllib.error.HTTPError as e:
        body = b""
        try:
            body = e.read(MAX_BYTES)
            if (e.headers.get("Content-Encoding") or "").lower() == "gzip":
                body = gunzip(body)  # error pages are compressed too
        except Exception:
            pass
        return {"status": e.code, "headers": e.headers, "body": body,
                "secs": time.monotonic() - t0, "error": ""}
    except Exception as e:  # DNS, TLS, timeout, proxy refusal
        return {"status": 0, "headers": {}, "body": b"", "secs": time.monotonic() - t0,
                "error": f"{type(e).__name__}: {e}"}


def norm(url):
    s = urlsplit(url)
    return urlunsplit((s.scheme.lower(), s.netloc.lower(), s.path or "/", s.query, ""))


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self.meta = {}
        self.canonical = None
        self.lang = None
        self.has_html = False
        self.hreflang = []
        self.h1 = []
        self.links = []
        self.imgs = 0
        self.imgs_no_alt = 0
        self.img_srcs = []
        self.dead_anchors = 0
        self.jsonld = []
        self.inline_js = []
        self.words = 0
        self._stack = []
        self._buf = None
        self._a = None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.has_html = True
            self.lang = a.get("lang") or None
        elif tag == "title" and self.title is None:
            self._buf = []
        elif tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            if name:
                self.meta[name] = a.get("content", "")
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel and self.canonical is None:
                self.canonical = a.get("href")
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a.get("href", "")))
        elif tag == "h1":
            self._buf = []
        elif tag == "a" and (a.get("href", "").strip() in ("", "#") or a.get("href", "").lower().startswith("javascript:")):
            self.dead_anchors += 1  # an <a> a crawler cannot follow
        elif tag == "a" and "href" in a:
            self._a = {"href": a["href"], "rel": a.get("rel", "").lower(), "text": []}
        elif tag == "img":
            self.imgs += 1
            if a.get("src"):
                self.img_srcs.append(a["src"])
            self.img_srcs += [c.split()[0] for c in a.get("srcset", "").split(",") if c.split()]
            if "alt" not in a:
                self.imgs_no_alt += 1
            if self._a is not None and a.get("alt"):
                self._a["text"].append(a["alt"])
        elif tag == "script":
            kind = a.get("type", "").lower()
            self._buf = []
            self._stack.append("ld" if "ld+json" in kind else ("js" if not a.get("src") else "skip"))
            return
        if tag == "source" and a.get("srcset"):  # <picture> variants
            self.img_srcs += [c.split()[0] for c in a["srcset"].split(",") if c.split()]
        if tag in ("style", "noscript", "template"):
            self._stack.append("skip")

    def handle_endtag(self, tag):
        if tag == "title" and self._buf is not None and self.title is None:
            self.title = " ".join("".join(self._buf).split())
            self._buf = None
        elif tag == "h1" and self._buf is not None:
            self.h1.append(" ".join("".join(self._buf).split()))
            self._buf = None
        elif tag == "a" and self._a is not None:
            self._a["text"] = " ".join("".join(self._a["text"]).split())
            self.links.append(self._a)
            self._a = None
        elif tag == "script" and self._stack:
            kind = self._stack.pop()
            text = "".join(self._buf or [])
            self._buf = None
            if kind == "ld":
                self.jsonld.append(text)
            elif kind == "js":
                self.inline_js.append(text)
        elif tag in ("style", "noscript", "template") and self._stack:
            self._stack.pop()

    def handle_data(self, data):
        if self._stack:
            if self._buf is not None:
                self._buf.append(data)
            return
        if self._buf is not None:
            self._buf.append(data)
        if self._a is not None:
            self._a["text"].append(data)
        self.words += len(data.split())


class Robots:
    """robots.txt with Google's matching: most specific user-agent group, longest rule
    wins, Allow wins a tie, `*` and `$` supported."""

    def __init__(self, text):
        self.groups = []  # (agents, rules)
        self.sitemaps = []
        agents, rules, last_was_agent = [], [], False
        for raw in text.splitlines():
            line = raw.split("#", 1)[0].strip()
            if ":" not in line:
                continue
            key, val = (p.strip() for p in line.split(":", 1))
            key = key.lower()
            if key == "sitemap":
                self.sitemaps.append(val)
            elif key == "user-agent":
                if not last_was_agent and (agents or rules):
                    self.groups.append((agents, rules))
                    agents, rules = [], []
                agents.append(val.lower())
                last_was_agent = True
            elif key in ("allow", "disallow"):
                rules.append((key, val))
                last_was_agent = False
        if agents:
            self.groups.append((agents, rules))

    def _rules_for(self, token):
        token = token.lower()
        exact = [r for a, rs in self.groups if token in a for r in rs]
        if any(token in a for a, _ in self.groups):
            return exact, token
        return [r for a, rs in self.groups if "*" in a for r in rs], "*"

    @staticmethod
    def _match(pattern, path):
        rx = re.escape(pattern).replace(r"\*", ".*")
        if rx.endswith(r"\$"):
            rx = rx[:-2] + "$"
        return re.match(rx, path) is not None

    def allowed(self, token, path):
        rules, _ = self._rules_for(token)
        best = ("allow", "")
        for kind, pat in rules:
            if pat and self._match(pat, path):
                if len(pat) > len(best[1]) or (len(pat) == len(best[1]) and kind == "allow"):
                    best = (kind, pat)
        return best[0] == "allow"

    def group_used(self, token):
        return self._rules_for(token)[1]


def jsonld_types(blocks):
    types, errors = [], []
    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            if t:
                types.extend(t if isinstance(t, list) else [t])
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    for b in blocks:
        try:
            walk(json.loads(b))
        except Exception as e:
            errors.append(str(e)[:120])
    return types, errors


def read_sitemaps(urls, limit=5000):
    entries, seen, queue, notes = {}, set(), deque(urls), []
    while queue and len(entries) < limit:
        u = queue.popleft()
        if u in seen:
            continue
        seen.add(u)
        r = fetch(u)
        if r["status"] != 200:
            notes.append(f"{u} -> HTTP {r['status']} {r['error']}".strip())
            continue
        try:
            root = ET.fromstring(r["body"])
        except ET.ParseError as e:
            notes.append(f"{u} -> XML parse error: {e}")
            continue
        for el in root:
            tag = el.tag.rsplit("}", 1)[-1]
            loc = next((c.text.strip() for c in el if c.tag.endswith("loc") and c.text), None)
            mod = next((c.text.strip() for c in el if c.tag.endswith("lastmod") and c.text), "")
            if not loc:
                continue
            if tag == "sitemap":
                queue.append(loc)
            elif tag == "url":
                entries[norm(loc)] = mod
    return entries, sorted(seen), notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base")
    ap.add_argument("--max-pages", type=int, default=200)
    ap.add_argument("--delay", type=float, default=0.2)
    ap.add_argument("--out", default="./seo-probe")
    ap.add_argument("--strategic", nargs="*", default=[], help="URLs or paths of the pages that must rank")
    ap.add_argument("--allow-host", nargs="*", default=[], metavar="HOST",
                    help="extra hosts the probe may fetch (for example one that serves the sitemap)")
    args = ap.parse_args()

    base = norm(args.base if "://" in args.base else "https://" + args.base)
    global START_KIND, DELAY
    DELAY = max(0.0, args.delay)
    ALLOWED_HOSTS.update(twins(urlsplit(base).netloc))
    for extra in args.allow_host:
        ALLOWED_HOSTS.update(twins(extra))
    START_KIND = classify_start(urlsplit(base).hostname or "")
    if START_KIND == "metadata":
        sys.exit(f"{base} resolves to a link-local or metadata address.\nNothing was measured.")
    home = fetch(base)
    hops = 0
    while home["status"] in (301, 302, 303, 307, 308) and hops < 5:  # start from where the site lives
        target = norm(urljoin(base, home["headers"].get("Location", "")))
        if refused(target):
            sys.exit(f"{base} redirects to {target}, which is {refused(target)}.\nNothing was measured. "
                     "If that is where the site lives, run the probe on that URL; to crawl an extra host, pass --allow-host.")
        base = target
        home, hops = fetch(base), hops + 1
    if home["status"] == 0:
        sys.exit(f"Cannot reach {base}: {home['error']}\nNothing was measured. Report this as 'could not check'.")
    site = urlsplit(base)
    origin = f"{site.scheme}://{site.netloc}"
    internal = lambda u: urlsplit(u).netloc.lower() == site.netloc

    # --- robots.txt -------------------------------------------------------
    r = fetch(origin + "/robots.txt")
    robots_status = r["status"]
    robots = Robots(r["body"].decode("utf-8", "replace") if robots_status == 200 else "")
    bots = {}
    for group, tokens in BOTS.items():
        for t in tokens:
            # A 5xx robots.txt makes Google stop crawling; a 4xx means no restrictions.
            ok = robots.allowed(t, "/") if robots_status < 500 else False
            bots[t] = {"purpose": group, "homepage_allowed": ok, "rule_group": robots.group_used(t)}

    # --- sitemap ----------------------------------------------------------
    sm_declared = list(robots.sitemaps)
    sitemap, sm_files, sm_notes = read_sitemaps(sm_declared)
    if not sm_declared:  # no Sitemap line: try the two conventional locations, quietly
        for guess in (origin + "/sitemap.xml", origin + "/sitemap_index.xml"):
            sitemap, sm_files, _ = read_sitemaps([guess])
            if sitemap:
                break
        else:
            sm_files, sm_notes = [], ["no Sitemap line in robots.txt and nothing at /sitemap.xml or /sitemap_index.xml"]

    # --- crawl ------------------------------------------------------------
    pages, links = {}, []
    depth = {base: 0}
    queue = deque([base])
    capped = False

    def visit(url, d):
        path = urlsplit(url).path + ("?" + urlsplit(url).query if urlsplit(url).query else "")
        rec = {"url": url, "depth": d, "status": None, "redirect_to": "", "blocked_by_robots": False,
               "content_type": "", "x_robots": "", "meta_robots": "", "canonical": "", "title": "",
               "meta_description": "", "meta_keywords": False, "h1": [], "lang": "", "hreflang": [],
               "words": 0, "imgs": 0, "imgs_no_alt": 0, "jsonld_types": [], "jsonld_errors": [],
               "script_only_paths": [], "secs": None, "error": "",
               "viewport": False, "content_encoding": "", "html_bytes": 0, "img_urls": [], "dead_anchors": 0}
        pages[url] = rec
        if not robots.allowed("Googlebot", path) and robots_status < 500:
            rec["blocked_by_robots"] = True
            return
        res = home if url == base else fetch(url)
        rec.update(status=res["status"], secs=round(res["secs"], 3), error=res["error"])
        h = res["headers"]
        rec["content_type"] = (h.get("Content-Type") or "").split(";")[0]
        rec["x_robots"] = ", ".join(h.get_all("X-Robots-Tag") or []) if hasattr(h, "get_all") else ""
        if res["status"] in (301, 302, 303, 307, 308):
            target = norm(urljoin(url, h.get("Location", "")))
            rec["redirect_to"] = target
            if internal(target) and target not in depth:
                depth[target] = d
                queue.appendleft(target)  # resolve the hop now so the target keeps this depth
            return
        if res["status"] != 200 or not is_html(rec["content_type"]):
            return
        p = PageParser()
        try:
            p.feed(res["body"].decode("utf-8", "replace"))
        except Exception as e:
            rec["error"] = f"HTML parse: {e}"
        types, errs = jsonld_types(p.jsonld)
        rec.update(title=p.title or "", meta_robots=p.meta.get("robots", "") or p.meta.get("googlebot", ""),
                   meta_description=p.meta.get("description", ""), meta_keywords="keywords" in p.meta,
                   canonical=norm(urljoin(url, p.canonical)) if p.canonical else "", h1=p.h1,
                   lang=p.lang or "", hreflang=p.hreflang, words=p.words, imgs=p.imgs,
                   imgs_no_alt=p.imgs_no_alt, jsonld_types=types, jsonld_errors=errs,
                   viewport="viewport" in p.meta, content_encoding=(h.get("Content-Encoding") or ""),
                   html_bytes=len(res["body"]), dead_anchors=p.dead_anchors,
                   img_urls=sorted({norm(urljoin(url, x)) for x in p.img_srcs if not x.startswith("data:")}))
        raw_targets = set()
        for a in p.links:
            href = a["href"].strip()
            if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                continue
            tgt = norm(urljoin(url, href))
            if urlsplit(tgt).scheme not in ("http", "https"):
                continue
            is_int = internal(tgt)
            raw_targets.add(urlsplit(tgt).path)
            links.append({"source": url, "target": tgt, "anchor": a["text"], "rel": a["rel"],
                          "internal": is_int, "raw_href": href})
            if is_int and tgt not in depth:
                depth[tgt] = d + 1
                queue.append(tgt)
        # Same-site paths that appear only inside inline scripts: links a non-rendering bot never sees.
        js = " ".join(p.inline_js)
        found = set(re.findall(r"""["'](/[A-Za-z0-9_\-./]{2,})["']""", js))
        found |= {a + "*" for a in re.findall(r"""["'](/[A-Za-z0-9_\-./]+/)["']\s*\+""", js)}
        found -= {x[:-1] for x in found if x.endswith("*")}
        rec["script_only_paths"] = sorted(x for x in found if x.rstrip("*") not in raw_targets
                                          and x.rstrip("/") != urlsplit(url).path.rstrip("/")
                                          and not re.search(r"\.(js|css|png|jpe?g|svg|webp|woff2?|json|ico)$", x))[:20]

    while queue:
        if len(pages) >= args.max_pages:
            capped = True
            break
        u = queue.popleft()
        if u not in pages:
            visit(u, depth[u])
    crawl_found = set(pages)
    for s_ in [norm(urljoin(base, x)) for x in args.strategic]:
        if s_ not in pages and internal(s_):
            visit(s_, -1)
    # Sitemap URLs the crawl never reached still get fetched: they are the orphan candidates.
    for u in sitemap:
        if u not in pages and internal(u) and len(pages) < args.max_pages + 500:
            visit(u, -1)
    while queue and len(pages) < args.max_pages + 500:  # redirect targets of sitemap-only URLs
        u = queue.popleft()
        if u not in pages:
            visit(u, -1)

    # --- derive -----------------------------------------------------------
    def final(url, seen=None):
        chain, seen = [], seen or set()
        while url in pages and pages[url]["redirect_to"] and url not in seen:
            seen.add(url)
            chain.append((url, pages[url]["status"]))
            url = pages[url]["redirect_to"]
        return url, chain

    def indexability(rec):
        if rec["blocked_by_robots"]:
            return "blocked by robots.txt"
        if rec["status"] in (301, 302, 303, 307, 308):
            return f"redirect ({rec['status']})"
        if rec["status"] != 200:
            return f"HTTP {rec['status']}" if rec["status"] else f"unreachable: {rec['error']}"
        if not is_html(rec["content_type"]):
            return "not HTML"
        if "noindex" in rec["meta_robots"].lower():
            return "noindex (meta robots)"
        if "noindex" in rec["x_robots"].lower() or "none" in rec["x_robots"].lower():
            return "noindex (X-Robots-Tag header)"
        if rec["canonical"] and rec["canonical"] != rec["url"]:
            return "canonical points elsewhere"
        return "indexable"

    inlinks = defaultdict(set)
    for l in links:
        if l["internal"] and l["source"] != l["target"]:
            inlinks[l["target"]].add(l["source"])
    for rec in pages.values():
        rec["indexability"] = indexability(rec)
        rec["inlinks"] = len(inlinks[rec["url"]])
        rec["in_sitemap"] = rec["url"] in sitemap

    html_pages = [p for p in pages.values() if p["status"] == 200 and is_html(p["content_type"])]
    indexable = [p for p in html_pages if p["indexability"] == "indexable"]

    def dupes(field):
        groups = defaultdict(list)
        for p in indexable + [q for q in html_pages if q["indexability"] != "indexable"]:
            v = p[field] if isinstance(p[field], str) else " | ".join(p[field])
            if v.strip():
                groups[v.strip().lower()].append(p["url"])
        return [{"value": k, "urls": v} for k, v in groups.items()
                if len({urlsplit(x).path for x in v}) > 1]  # parameter twins of one path are reported separately

    link_issues = []
    for l in links:
        if not l["internal"] or l["target"] not in pages:
            continue
        t = pages[l["target"]]
        if t["blocked_by_robots"] or t["status"] == 200:
            continue
        end, chain = final(l["target"])
        link_issues.append({"source": l["source"], "anchor": l["anchor"], "target": l["target"],
                            "status": t["status"], "final_url": end if chain else "",
                            "hops": [f"{u} [{s}]" for u, s in chain]})

    rand = "".join(random.choice(string.ascii_lowercase) for _ in range(16))
    soft = fetch(f"{origin}/{rand}-probe-404")
    err_links = []
    if soft["body"]:
        ep = PageParser()
        try:
            ep.feed(soft["body"].decode("utf-8", "replace"))
        except Exception:
            pass
        err_links = sorted({urlsplit(norm(urljoin(origin + "/", a["href"]))).path for a in ep.links
                            if internal(norm(urljoin(origin + "/", a["href"])))})
    # Trailing-slash twins of real pages: each should redirect to the real URL or answer 404.
    slash = []
    for p in [q for q in indexable if q["url"] != base and not urlsplit(q["url"]).query][:8]:
        sp = urlsplit(p["url"])
        twin = urlunsplit((sp.scheme, sp.netloc, sp.path[:-1] if sp.path.endswith("/") else sp.path + "/", "", ""))
        if twin in pages:
            continue
        res = fetch(twin)
        if res["status"] == 200:
            tp = PageParser()
            try:
                tp.feed(res["body"].decode("utf-8", "replace"))
            except Exception:
                pass
            canon = norm(urljoin(twin, tp.canonical)) if tp.canonical else ""
            if canon != p["url"]:
                slash.append({"url": twin, "status": 200, "twin_of": p["url"], "title": tp.title or "",
                              "problem": "serves a different page (soft 404)" if (tp.title or "") != p["title"]
                              else "duplicate without a canonical to the real URL"})
    # Images: status and size of up to 40 distinct same-site image files.
    img_pages = defaultdict(list)
    for p in html_pages:
        for i in p["img_urls"]:
            if internal(i):
                img_pages[i].append(p["url"])
    bad_imgs = []
    for i in list(img_pages)[:40]:
        res = fetch(i)
        size = len(res["body"])
        if res["status"] != 200 or size == 0 or "image" not in (res["headers"].get("Content-Type") or ""):
            bad_imgs.append({"image": i, "status": res["status"], "bytes": size,
                             "content_type": (res["headers"].get("Content-Type") or ""), "used_on": img_pages[i][:3]})
    bot_ua = {}
    for name, ua in BOT_UAS.items():
        res = fetch(base, ua=ua)
        bot_ua[name] = {"status": res["status"] or res["error"], "bytes": len(res["body"]),
                        "differs_from_browser": res["status"] != home["status"]
                        or abs(len(res["body"]) - len(home["body"])) > max(2000, len(home["body"]) // 2)}

    def directives(rec):
        return (rec["meta_robots"] + "," + rec["x_robots"]).lower().replace(" ", "")
    variants = {}
    host = site.hostname or ""
    if not re.match(r"^(localhost|[\d.]+|\[.*\])$", host):
        bare = host[4:] if host.startswith("www.") else host
        # www twins only make sense for an apex domain (or a host that already uses www)
        names = [bare, f"www.{bare}"] if host.startswith("www.") or bare.count(".") == 1 else [bare]
        for v in [f"{sch}://{n}/" for sch in ("http", "https") for n in names]:
            hops_, cur = [], v
            for _ in range(6):
                res = fetch(cur, timeout=10)
                hops_.append(f"{cur} [{res['status'] or 'NOT REACHABLE FROM HERE, not a site finding: ' + res['error'][:80]}]")
                if res["status"] not in (301, 302, 303, 307, 308):
                    break
                cur = urljoin(cur, res["headers"].get("Location", ""))
                if refused(cur):  # report where it points, do not follow it off the site
                    hops_.append(f"{cur} [not followed: off-site]")
                    break
            variants[v] = hops_

    strategic = [norm(urljoin(base, s)) for s in args.strategic]
    linked_anywhere = {urlsplit(l["target"]).path.rstrip("/") for l in links if l["internal"]}
    for p in html_pages:  # a path some other page links in raw HTML is not script-only
        p["script_only_paths"] = [x for x in p["script_only_paths"] if x.rstrip("*").rstrip("/") not in linked_anywhere
                                  or x.endswith("*")]
    lastmods = [m for m in sitemap.values() if m]
    times = [p["secs"] for p in html_pages if p["secs"] is not None]
    C = {
        "non_indexable_pages": [{"url": p["url"], "why": p["indexability"], "in_sitemap": p["in_sitemap"]}
                                for p in pages.values() if p["indexability"] not in ("indexable", "not HTML")],
        "sitemap_urls_not_indexable": [{"url": u, "why": pages[u]["indexability"]} for u in sitemap
                                       if u in pages and pages[u]["indexability"] != "indexable"],
        "indexable_pages_missing_from_sitemap": [p["url"] for p in indexable if not p["in_sitemap"]] if sitemap else [],
        "orphans_in_sitemap_without_raw_html_inlinks": [u for u in sitemap if u in pages and u != base
                                                        and not inlinks[u] and pages[u]["status"] == 200],
        "internal_links_to_redirects_or_errors": link_issues,
        "redirect_chains_or_temporary_redirects": [
            {"start": u, "hops": [f"{a} [{s}]" for a, s in final(u)[1]], "final_url": final(u)[0]}
            for u, p in pages.items() if p["redirect_to"]
            and (len(final(u)[1]) > 1 or p["status"] in (302, 303, 307))],
        "internal_nofollow_links": [{"source": l["source"], "target": l["target"], "anchor": l["anchor"]}
                                    for l in links if l["internal"] and "nofollow" in l["rel"]],
        "generic_or_empty_anchors": [{"source": l["source"], "target": l["target"], "anchor": l["anchor"]}
                                     for l in links if l["internal"] and l["anchor"].strip().lower() in GENERIC_ANCHORS | {""}],
        "internal_links_with_tracking_params_or_http": [
            {"source": l["source"], "target": l["target"]} for l in links if l["internal"]
            and (TRACKING.search(urlsplit(l["target"]).query) or (site.scheme == "https" and l["target"].startswith("http://")))],
        "deep_pages_over_3_clicks": [{"url": p["url"], "depth": p["depth"]} for p in indexable if p["depth"] > 3],
        "pages_with_script_only_link_paths": [{"url": p["url"], "paths": p["script_only_paths"]}
                                              for p in html_pages if p["script_only_paths"]],
        "thin_raw_html_under_100_words": [{"url": p["url"], "words": p["words"]} for p in indexable if p["words"] < 100],
        "missing_title": [p["url"] for p in indexable if not p["title"]],
        "duplicate_titles": dupes("title"),
        "missing_meta_description": [p["url"] for p in indexable if not p["meta_description"]],
        "duplicate_meta_descriptions": dupes("meta_description"),
        "missing_h1": [p["url"] for p in indexable if not p["h1"]],
        "multiple_h1": [{"url": p["url"], "h1": p["h1"]} for p in indexable if len(p["h1"]) > 1],
        "duplicate_h1": dupes("h1"),
        "missing_html_lang": [p["url"] for p in html_pages if not p["lang"]],
        "jsonld_parse_errors": [{"url": p["url"], "errors": p["jsonld_errors"]} for p in html_pages if p["jsonld_errors"]],
        "host_variants_answering_200_without_redirect": [v for v, h in variants.items()
                                                         if len(h) == 1 and h[0].endswith("[200]") and norm(v) != base],
        "indexable_parameter_urls_without_canonical": [p["url"] for p in indexable
                                                       if urlsplit(p["url"]).query and not p["canonical"]],
        "snippet_restricted_pages": [{"url": p["url"], "directives": (p["meta_robots"] + " " + p["x_robots"]).strip()}
                                     for p in indexable if "nosnippet" in directives(p) or "max-snippet:0" in directives(p)],
        "bot_user_agents_treated_differently": [{"bot": k, **v} for k, v in bot_ua.items() if v["differs_from_browser"]],
        "anchors_without_crawlable_href": [{"url": p["url"], "count": p["dead_anchors"]} for p in html_pages if p["dead_anchors"]],
        "paginated_pages_canonicalised_elsewhere": [{"url": p["url"], "canonical": p["canonical"]} for p in html_pages
                                                    if PAGINATED.search(p["url"]) and p["canonical"] and p["canonical"] != p["url"]],
        "broken_or_empty_images": bad_imgs,
        "trailing_slash_twins_answering_200": slash,
        "missing_viewport_meta": [p["url"] for p in html_pages if not p["viewport"]],
        "uncompressed_html_over_2kb": [p["url"] for p in html_pages if not p["content_encoding"] and p["html_bytes"] > 2048],
        "images_missing_alt": [{"url": p["url"], "count": p["imgs_no_alt"]} for p in html_pages if p["imgs_no_alt"]],
    }
    if strategic:
        C["strategic_pages"] = [
            {"url": u, **({**{k: pages[u][k] for k in ("status", "indexability", "depth", "inlinks", "in_sitemap", "title")},
                           "redirect_to": pages[u]["redirect_to"], "linked_from_homepage": base in inlinks[u],
                           "inlink_sources": sorted(inlinks[u])[:10]}
                          if u in pages else {"status": "not fetched (off-site or over the cap)"})} for u in strategic]
    jsonld_by_type = defaultdict(int)
    for p in html_pages:
        for t in set(p["jsonld_types"]):
            jsonld_by_type[t] += 1
    out = {
        "base": base, "run_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "view": "raw HTML, no JavaScript executed", "crawl_capped": capped, "max_pages": args.max_pages,
        "totals": {"urls_seen": len(pages), "urls_found_by_crawl": len(crawl_found),
                   "html_200": len(html_pages), "indexable": len(indexable),
                   "blocked_by_robots_not_fetched": sum(1 for p in pages.values() if p["blocked_by_robots"]),
                   "redirects": sum(1 for p in pages.values() if p["redirect_to"]),
                   "errors_4xx_5xx": sum(1 for p in pages.values() if (p["status"] or 0) >= 400),
                   "sitemap_urls": len(sitemap)},
        "robots_txt": {"status": robots_status, "sitemap_lines": sm_declared, "bots": bots},
        "sitemap": {"files_read": sm_files, "notes": sm_notes, "distinct_lastmod_values": len(set(lastmods)),
                    "urls_with_lastmod": len(lastmods)},
        "unknown_url_probe": {"url": f"{origin}/{rand}-probe-404", "status": soft["status"],
                              "soft_404": soft["status"] == 200, "internal_links_on_error_page": err_links},
        "host_variants": variants,
        "bot_user_agent_responses": bot_ua,
        "response_time_secs": {"note": "one sample per page from this machine; not a Core Web Vitals measurement",
                               "median": round(statistics.median(times), 3) if times else None,
                               "slowest": sorted(((p["secs"], p["url"]) for p in html_pages if p["secs"]), reverse=True)[:5]},
        "jsonld_pages_by_type": dict(jsonld_by_type),
        "pages_with_meta_keywords": sum(1 for p in html_pages if p["meta_keywords"]),
        "checks": C,
    }

    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "site.json"), "w") as f:
        json.dump(out, f, indent=1)
    cols = ["url", "status", "indexability", "depth", "inlinks", "in_sitemap", "redirect_to", "canonical",
            "meta_robots", "x_robots", "title", "meta_description", "h1", "lang", "words", "imgs_no_alt",
            "jsonld_types", "jsonld_errors", "script_only_paths", "secs"]
    with open(os.path.join(args.out, "pages.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for p in pages.values():
            w.writerow([" | ".join(map(str, p[c])) if isinstance(p[c], list) else p[c] for c in cols])
    with open(os.path.join(args.out, "links.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "target", "anchor", "rel", "internal", "target_status"])
        for l in links:
            w.writerow([l["source"], l["target"], l["anchor"], l["rel"], l["internal"],
                        pages[l["target"]]["status"] if l["target"] in pages else ""])

    t = out["totals"]
    print(f"# site_probe: {base}  ({out['run_at_utc']}, raw HTML view)")
    print(f"URLs seen {t['urls_seen']} = HTML 200 {t['html_200']} (indexable {t['indexable']}) + blocked by robots.txt, not fetched "
          f"{t['blocked_by_robots_not_fetched']} + redirects {t['redirects']} + errors {t['errors_4xx_5xx']} + other | in sitemap {t['sitemap_urls']}"
          + ("  [CRAWL CAPPED: counts are a floor, raise --max-pages]" if capped else ""))
    print(f"robots.txt HTTP {robots_status} | Sitemap line: {'yes' if sm_declared else 'NO'} | "
          f"unknown URL returns HTTP {soft['status']}" + (" (soft 404)" if soft["status"] == 200 else ""))
    print(f"error page: {len(err_links)} internal links" + (" (menu and footer count too; see site.json)" if err_links else ""))
    if not variants:
        print("host variants (http/https, www/bare): NOT CHECKED on a local or IP host")
    blocked = [f"{b} ({v['purpose']})" for b, v in bots.items() if not v["homepage_allowed"]]
    print("bots blocked at /: " + (", ".join(blocked) or "none"))
    if lastmods and len(set(lastmods)) == 1 and len(lastmods) > 3:
        print(f"sitemap: all {len(lastmods)} lastmod values are identical ({lastmods[0]}): "
              "a lead. True for a site published that day; otherwise the dates are generated, not real")
    for n in sm_notes:
        print("sitemap note: " + n)
    print("\nCandidates (count, first example). Full lists: site.json -> checks")
    for name, items in C.items():
        if items and name != "strategic_pages":
            ex = items[0]
            ex = ex if isinstance(ex, str) else json.dumps(ex)
            extra = ""
            if name == "internal_nofollow_links":
                extra = f" ({len({i['target'] for i in items})} distinct targets; a nav link repeats per page)"
            print(f"- {name}: {len(items)}{extra}  e.g. {ex[:200]}")
    for s in C.get("strategic_pages", []):
        print("strategic: " + json.dumps(s))
    print(f"\nWrote {args.out}/site.json, pages.csv, links.csv")


if __name__ == "__main__":
    main()
