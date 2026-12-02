#!/usr/bin/env bash
# Eval for seo-audit: design contract + a behavioral test of the bundled probe.
#
# The audit itself is model-written, so this eval pins what a model cannot be trusted to
# hold by itself:
#   1. the contract in SKILL.md and references/ (evidence rule, phases, skip list, no vendors);
#   2. scripts/site_probe.py, run against a local fixture shop with seeded defects
#      (tests/fixtures/site.py, documented in tests/fixtures/ground-truth.md). Every seeded
#      defect the probe is responsible for must be detected, and nothing may be detected
#      on the pages seeded as clean.
# The with-skill vs without-skill comparison is a model run; its method and last result
# are in tests/README.md.
#
# Usage: bash tests/eval.sh      (PYTHON=/path/to/python3 to pick an interpreter)
# Exit 0 on pass, 1 on any failure. A skipped check prints SKIP and is not a pass.
set -u
cd "$(dirname "$0")/.."
PY=${PYTHON:-python3}; export PYTHONDONTWRITEBYTECODE=1
PASS=0; FAIL=0; SKIP=0
pass() { echo "PASS  $1"; PASS=$((PASS+1)); }
fail() { echo "FAIL  $1"; FAIL=$((FAIL+1)); }
skip() { echo "SKIP  $1"; SKIP=$((SKIP+1)); }
chk() { grep -qF -- "$2" "${3:-SKILL.md}" && pass "$1" || fail "$1 (missing: $2)"; }

echo "== Frontmatter =="
head -1 SKILL.md | grep -qx -- '---' && pass "frontmatter opens" || fail "frontmatter opens"
fm=$(awk 'NR==1{next} /^---$/{exit} {print}' SKILL.md)
grep -qx 'name: seo-audit' <<<"$fm" && pass "name matches dir" || fail "name matches dir"
dlen=$(grep -E '^description: ' <<<"$fm" | sed 's/^description: //' | tr -d '\n' | wc -c)
[ "$dlen" -gt 100 ] && [ "$dlen" -le 1024 ] && pass "description $dlen chars (<=1024)" || fail "description $dlen chars"
grep -qi 'use when' <<<"$fm" && pass "description has triggers" || fail "description has triggers"
grep -qi 'not for' <<<"$fm" && pass "description has a negative trigger" || fail "description has a negative trigger"
lines=$(wc -l < SKILL.md)
[ "$lines" -le 500 ] && pass "SKILL.md $lines lines (<=500)" || fail "SKILL.md $lines lines"
[ ! -e README.md ] && pass "no README.md in skill dir" || fail "README.md in skill dir"

echo "== Contract =="
chk "rule: evidence only" "**Evidence only.**"
chk "rule: counts from this run" "computed from data gathered in this run"
chk "rule: four parts per finding" "**Every finding has four parts:**"
chk "rule: strategic pages first" "**Strategic pages first.**"
chk "rule: root causes" "**Root causes, not symptoms.**"
chk "rule: probabilities" "**Probabilities, never promises.**"
chk "rule: ask, don't invent" "**Ask, don't invent.**"
chk "rule: skip busywork" "**Skip the busywork.**"
chk "rule: no vendor steering" "**No vendor steering.**"
for n in 0 1 8 9; do chk "phase $n present" "## Phase $n:"; done
chk "phases 2-7 present" "## Phases 2 to 7"
for p in 2 3 4 5 6 7; do chk "phase $p bullet" "**Phase $p,"; done
chk "could-not-check section" "Could not check"
chk "recount before sending" "recount"
chk "AI crawlers are a decision" "AI crawlers are a decision"
chk "speed needs data" "response times are not a speed finding"
chk "Gotchas section" "## Gotchas"
chk "Changelog section" "## Changelog"
chk "gotcha: header noindex" "X-Robots-Tag"
chk "gotcha: soft 404" "soft 404"
chk "gotcha: capped crawl" "capped crawl"

echo "== References =="
for f in checks skip-list structured-data deliverable data-sources sources ai-visibility site-types; do
  [ -s "references/$f.md" ] && pass "references/$f.md exists" || fail "references/$f.md missing"
  grep -qF "references/$f.md" SKILL.md && pass "$f.md linked from SKILL.md" || fail "$f.md not linked from SKILL.md"
done
for p in 2 3 4 5 6 7; do chk "checks.md covers phase $p" "## Phase $p:" references/checks.md; done
chk "checks: INP is a Core Web Vital" "LCP, INP and CLS" references/checks.md
chk "checks: AI bots split by purpose" "ai_training" references/checks.md
chk "skip-list: disavow" "disavow" references/skip-list.md
chk "skip-list: llms.txt" "llms.txt" references/skip-list.md
chk "skip-list: keyword density" "Keyword density" references/skip-list.md
chk "skip-list: meta keywords" "Meta keywords" references/skip-list.md
chk "skip-list: cannibalization rule" "same intent **and** the same angle" references/skip-list.md
chk "structured data: visible facts only" "visible on the page" references/structured-data.md
chk "structured data: keep valid ratings" "Keep valid ratings" references/structured-data.md
chk "structured data: self-serving ratings" "self-serving" references/structured-data.md
chk "structured data: retired types" "Retired or restricted" references/structured-data.md
for col in Priority Issue "Why it matters" "Exact fix" Example Pages Effort Confidence; do
  chk "deliverable column: $col" "$col" references/deliverable.md
done
chk "deliverable: questions for the owner" "Questions for the owner" references/deliverable.md
chk "deliverable: how to verify" "How to verify" references/deliverable.md
chk "checks: manual-action gate" "Manual action or security issue" references/checks.md
chk "checks: spam-policy screen" "Scaled content abuse" references/checks.md
chk "ai-visibility: no extra requirements" "No extra requirements exist" references/ai-visibility.md
chk "ai-visibility: the exclusion control" "Search generative AI control" references/ai-visibility.md
chk "ai-visibility: do-not-recommend list" "Do not recommend:" references/ai-visibility.md
chk "site-types: review and affiliate sites" "## Review and affiliate sites" references/site-types.md
chk "checks: discoverability" "The site is discoverable at all" references/checks.md
chk "deliverable: checked and sound" "Checked and sound" references/deliverable.md
chk "site-types: crawl budget only at scale" "Crawl budget is a concern only at scale" references/site-types.md
chk "site-types: pagination canonical" "Do not canonicalise page 2 to page 1" references/site-types.md
chk "skip-list: chunking" "Chunking" references/skip-list.md
chk "skip-list: tool scores" "health score" references/skip-list.md
chk "sources: dated" "Last reviewed:" references/sources.md
# every check key that checks.md cites must be a key the probe actually emits
missing=0
for k in $(grep -oE '`[a-z_0-9]+(\.[a-z_0-9]+)?`' references/checks.md | tr -d '`' | sort -u); do
  case "$k" in checks|code|p|span|*.csv|*.json) continue;; esac
  grep -qF "\"${k##*.}\"" scripts/site_probe.py || { echo "  checks.md cites \`$k\`, absent from the probe"; missing=1; }
done
[ $missing = 0 ] && pass "checks.md keys all exist in the probe" || fail "checks.md cites a key the probe does not emit"

echo "== No vendor steering, no fixture bleed =="
SHIP="SKILL.md references scripts"
# Product names are assembled so this file does not match itself in a wider scan.
vendors="chat""seo|crawl""observer|sem""rush|ah""refs|screaming ""frog|site""bulb|moz\.com|trust""pilot"
# sources.md is exempt: it cites studies by their publisher. Nothing there is a recommendation.
hits=$(grep -rniE --exclude-dir=__pycache__ --exclude=sources.md "$vendors" $SHIP)
[ -z "$hits" ] && pass "no named commercial SEO product in shipped files" || { echo "$hits"; fail "named commercial product present"; }
hits=$(grep -rniE --exclude-dir=__pycache__ 'teapot|kiln' $SHIP)
[ -z "$hits" ] && pass "fixture content does not appear in the skill (no answer leak)" || { echo "$hits"; fail "fixture content in skill"; }
hits=$(grep -rniE --exclude-dir=__pycache__ 'will rank|guarantee[ds]? (a |top |first|rank)|#1 on google' SKILL.md scripts)
[ -z "$hits" ] && pass "skill text promises no ranking" || { echo "$hits"; fail "ranking promise in skill text"; }

echo "== Probe: static =="
PYTHONDONTWRITEBYTECODE=1 $PY -c "import ast,sys;ast.parse(open(\"scripts/site_probe.py\").read())" 2>/dev/null && pass "probe compiles" || fail "probe compiles"
imports=$(grep -E '^(import|from) ' scripts/site_probe.py | awk '{print $2}' | cut -d. -f1 | sort -u | tr '\n' ' ')
bad=$($PY - "$imports" <<'PYEOF'
import sys
print(" ".join(m for m in sys.argv[1].split() if m not in sys.stdlib_module_names))
PYEOF
)
[ -z "$bad" ] && pass "probe imports standard library only" || fail "probe imports non-stdlib: $bad"

echo "== Probe: behavior on the seeded fixture =="
out=$(mktemp -d); log="$out/server.log"
$PY tests/fixtures/site.py 0 > "$log" 2>&1 &
srv=$!
trap 'kill $srv 2>/dev/null; rm -rf "$out"' EXIT
port=""; for _ in $(seq 1 50); do port=$(head -1 "$log" 2>/dev/null); [ -n "$port" ] && break; sleep 0.1; done
if [ -z "$port" ]; then
  fail "fixture server did not start"
else
  NO_PROXY=127.0.0.1 no_proxy=127.0.0.1 $PY scripts/site_probe.py "http://127.0.0.1:$port" --delay 0 --out "$out" \
    --strategic /products/blue-teapot /products/red-teapot > "$out/summary.txt" 2>&1 \
    && pass "probe ran against the fixture" || { cat "$out/summary.txt"; fail "probe exited non-zero"; }
  for f in site.json pages.csv links.csv; do [ -s "$out/$f" ] && pass "probe wrote $f" || fail "probe did not write $f"; done
  $PY - "$out/site.json" "http://127.0.0.1:$port" <<'PYEOF'
import json, sys
d = json.load(open(sys.argv[1])); B = sys.argv[2]; C = d["checks"]
ok = True
def t(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name); ok = ok and bool(cond)
u = lambda p: B + p
why = {x["url"]: x["why"] for x in C["non_indexable_pages"]}
t("D1 meta noindex on a product", "meta robots" in why.get(u("/products/blue-teapot"), ""))
t("D2 canonical points elsewhere", why.get(u("/products/green-teapot")) == "canonical points elsewhere")
t("D3 robots.txt block recorded, page not fetched", why.get(u("/collections/sale/")) == "blocked by robots.txt")
bots = d["robots_txt"]["bots"]
t("D4 AI search bots blocked", not bots["OAI-SearchBot"]["homepage_allowed"] and not bots["PerplexityBot"]["homepage_allowed"])
t("D4 other bots not reported as blocked", all(v["homepage_allowed"] for k, v in bots.items() if k not in ("OAI-SearchBot", "PerplexityBot")))
t("D5 no Sitemap line", d["robots_txt"]["sitemap_lines"] == [])
t("D5 sitemap still found at the conventional path", d["totals"]["sitemap_urls"] == 17)
bad = {x["url"] for x in C["sitemap_urls_not_indexable"]}
t("D6 sitemap lists redirect, 404 and non-indexable URLs", {u("/products/old-teapot"), u("/products/discontinued"), u("/products/blue-teapot")} <= bad)
t("D6 live product missing from sitemap", u("/products/red-teapot") in C["indexable_pages_missing_from_sitemap"])
li = {(x["source"], x["target"]): x for x in C["internal_links_to_redirects_or_errors"]}
r = li.get((u("/"), u("/products/old-teapot")), {})
t("D7 link into redirect: anchor, final URL, both hops", r.get("anchor") == "our classic red teapot" and r.get("final_url") == u("/products/red-teapot") and len(r.get("hops", [])) == 2)
t("D7 chain with a temporary hop listed", any("[302]" in h for x in C["redirect_chains_or_temporary_redirects"] for h in x["hops"]))
t("D8 internal link to a 404", li.get((u("/blog/how-to-brew-oolong"), u("/products/discontinued")), {}).get("status") == 404)
t("D9 orphan without raw-HTML inlinks", C["orphans_in_sitemap_without_raw_html_inlinks"] == [u("/products/white-teapot")])
t("D9 script-only link paths flagged on the collection", any(x["url"] == u("/collections/teapots") for x in C["pages_with_script_only_link_paths"]))
t("D10 deep page, depth 4", {"url": u("/products/black-teapot"), "depth": 4} in C["deep_pages_over_3_clicks"])
t("D11 soft 404", d["unknown_url_probe"]["soft_404"] is True)
t("D11 error page links listed, none to a product", d["unknown_url_probe"]["internal_links_on_error_page"] and not any("/products/" in x for x in d["unknown_url_probe"]["internal_links_on_error_page"]))
t("D11 trailing-slash twin flagged as a soft 404", any(x["url"] == u("/collections/teapots/") and "soft 404" in x["problem"] for x in C["trailing_slash_twins_answering_200"]))
t("viewport missing on all 18 pages", len(C["missing_viewport_meta"]) == 18)
t("healthy images are not flagged", C["broken_or_empty_images"] == [])
t("D21 Bingbot user agent refused, others served", [x["bot"] for x in C["bot_user_agents_treated_differently"]] == ["Bingbot"] and d["bot_user_agent_responses"]["Bingbot"]["status"] == 403)
t("no false alarms: snippets, dead anchors, pagination canonicals", C["snippet_restricted_pages"] == [] and C["anchors_without_crawlable_href"] == [] and C["paginated_pages_canonicalised_elsewhere"] == [])
t("strategic rows carry inlink sources and homepage flag", all("inlink_sources" in s and "linked_from_homepage" in s for s in C["strategic_pages"]))
t("no false alarms: host variants, parameter twins", C["host_variants_answering_200_without_redirect"] == [] and C["indexable_parameter_urls_without_canonical"] == [])
t("totals add up", d["totals"]["urls_seen"] == 22 and d["totals"]["blocked_by_robots_not_fetched"] == 1 and d["totals"]["redirects"] == 2 and d["totals"]["errors_4xx_5xx"] == 1)
dt = C["duplicate_titles"]
t("D12 duplicate title, exactly one group of two", len(dt) == 1 and sorted(dt[0]["urls"]) == [u("/products/blue-teapot"), u("/products/green-teapot")])
t("D13 missing H1 only on the collection", C["missing_h1"] == [u("/collections/teapots")])
t("D14 JSON-LD parse error only on the green teapot", [x["url"] for x in C["jsonld_parse_errors"]] == [u("/products/green-teapot")])
t("D15 header noindex", "X-Robots-Tag" in why.get(u("/collections/gift-sets"), ""))
nf = {x["target"] for x in C["internal_nofollow_links"]}
t("D16 nofollow only on links to the main collection", nf == {u("/collections/teapots")})
ga = {(x["source"], x["anchor"].lower()) for x in C["generic_or_empty_anchors"]}
t("D19 generic anchors", {(u("/"), "click here"), (u("/blog/how-to-brew-oolong"), "click here"), (u("/blog/how-to-brew-oolong"), "learn more")} == ga)
t("valid JSON-LD types read", d["jsonld_pages_by_type"].get("Product") == 1 and d["jsonld_pages_by_type"].get("BlogPosting") == 1)
t("redirect target keeps the depth of the link (red teapot at 1)", next(s for s in C["strategic_pages"] if s["url"] == u("/products/red-teapot"))["depth"] == 1)
t("totals: 14 indexable of 18 HTML pages", d["totals"]["indexable"] == 14 and d["totals"]["html_200"] == 18)
t("identical lastmod detected", d["sitemap"]["distinct_lastmod_values"] == 1)
t("no host-variant claims on a local host", d["host_variants"] == {})
t("crawl not reported as capped", d["crawl_capped"] is False)
t("clean pages stay clean (about, contact, privacy indexable)", all(u(p) not in why for p in ("/about", "/contact", "/legal/privacy")))
sys.exit(0 if ok else 1)
PYEOF
  [ $? = 0 ] && pass "fixture assertions block" || fail "fixture assertions block"
  grep -q "soft 404" "$out/summary.txt" && pass "summary prints the soft-404 warning" || fail "summary lacks soft-404 warning"
  # unreachable site: must exit non-zero and say nothing was measured
  NO_PROXY=127.0.0.1 no_proxy=127.0.0.1 $PY scripts/site_probe.py "http://127.0.0.1:1" --out "$out/none" > "$out/none.txt" 2>&1
  [ $? -ne 0 ] && grep -q "Nothing was measured" "$out/none.txt" && pass "unreachable site: fails loudly, measures nothing" || fail "unreachable site handling"
  # capped crawl must say so
  NO_PROXY=127.0.0.1 no_proxy=127.0.0.1 $PY scripts/site_probe.py "http://127.0.0.1:$port" --delay 0 --max-pages 5 --out "$out/cap" > "$out/cap.txt" 2>&1
  grep -q "CRAWL CAPPED" "$out/cap.txt" && pass "capped crawl is announced" || fail "capped crawl not announced"
fi

echo "== Probe stays on the audited site =="
if [ -n "$port" ]; then
  for bad in go-file go-metadata; do
    NO_PROXY=127.0.0.1 no_proxy=127.0.0.1 $PY scripts/site_probe.py "http://127.0.0.1:$port/$bad" --out "$out/$bad" > "$out/$bad.txt" 2>&1
    [ $? -ne 0 ] && grep -q "refused" "$out/$bad.txt" && grep -q "Nothing was measured" "$out/$bad.txt" \
      && pass "start-URL redirect to /$bad target is refused" || { cat "$out/$bad.txt"; fail "hostile redirect followed: $bad"; }
  done
  NO_PROXY=127.0.0.1 no_proxy=127.0.0.1 $PY scripts/site_probe.py "http://169.254.169.254/" --out "$out/meta-ip" > "$out/meta-ip.txt" 2>&1
  [ $? -ne 0 ] && grep -q "Nothing was measured" "$out/meta-ip.txt" \
    && pass "start-URL metadata IP is refused, nothing measured" || { cat "$out/meta-ip.txt"; fail "start-URL metadata IP was fetched"; }
fi
$PY - <<'PYEOF'
import importlib.util, sys
spec = importlib.util.spec_from_file_location("probe", "scripts/site_probe.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.ALLOWED_HOSTS.update(m.twins("shop.example"))
cases = ["file:///etc/hostname", "ftp://shop.example/x", "http://169.254.169.254/", "http://127.0.0.1/", "https://evil.example/sitemap.xml", "data:text/plain,x", "http:///nohost"]
ok = all(m.fetch(u)["status"] == 0 and m.fetch(u)["error"].startswith("refused") for u in cases)
ok = ok and not m.refused("https://shop.example/a") and not m.refused("http://www.shop.example/")
entries, files, notes = m.read_sitemaps(["https://evil.example/sitemap.xml", "file:///etc/passwd"])
ok = ok and entries == {} and len(notes) == 2 and all("refused" in n for n in notes)
# An IP on the allowlist is still refused if it is metadata or (when the start URL is public) loopback.
m.ALLOWED_HOSTS.update(m.twins("169.254.169.254"))
m.ALLOWED_HOSTS.update(m.twins("127.0.0.1"))
ok = ok and m.refused("http://169.254.169.254/").startswith("refused")
ok = ok and m.refused("http://127.0.0.1/").startswith("refused")
m.START_KIND = "loopback"
ok = ok and not m.refused("http://127.0.0.1/")
ok = ok and m.refused("http://169.254.169.254/").startswith("refused")
m.START_KIND = "public"
ok = ok and m.is_html("application/xhtml+xml") and m.is_html("text/html") and not m.is_html("application/pdf")
import gzip, io
buf = io.BytesIO()
with gzip.GzipFile(fileobj=buf, mode="wb") as g:
    g.write(b"x" * (m.MAX_DECODED + 1))
try:
    m.gunzip(buf.getvalue())
    ok = False
except ValueError:
    pass
small = io.BytesIO()
with gzip.GzipFile(fileobj=small, mode="wb") as g:
    g.write(b"ok")
ok = ok and m.gunzip(small.getvalue()) == b"ok"
sys.exit(0 if ok else 1)
PYEOF
[ $? = 0 ] && pass "fetch refuses file, ftp, data, loopback, link-local, metadata IPs even if allowlisted, and off-site hosts; sitemaps too" || fail "fetch allowlist"

echo "== Probe connects to the address it checked (no DNS rebinding gap) =="
if [ -n "$port" ]; then
NO_PROXY="127.0.0.1,rebind.invalid" no_proxy="127.0.0.1,rebind.invalid" $PY - "$port" <<'PYEOF'
import importlib.util, sys
spec = importlib.util.spec_from_file_location("probe", "scripts/site_probe.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
port = sys.argv[1]
name = f"rebind.invalid:{port}"          # a name the system resolver cannot resolve
m.ALLOWED_HOSTS.add(name)
answers = [["127.0.0.1"]]                # what the probe's one resolution returns
calls = []
def fake(host):
    calls.append(host); return answers[0]
m.host_addrs = fake
m.START_KIND = "loopback"
r = m.fetch(f"http://{name}/about")
# Success proves the socket went to the checked address: a second lookup of the name would fail.
ok = r["status"] == 200 and b"About" in r["body"] and len(calls) == 1
m.START_KIND = "public"
for hostile in (["169.254.169.254"], ["10.0.0.5"], ["127.0.0.1"], ["93.184.216.34", "169.254.169.254"]):
    answers[0] = hostile
    r = m.fetch(f"http://{name}/about")
    ok = ok and r["status"] == 0 and r["error"].startswith("refused")
sys.exit(0 if ok else 1)
PYEOF
[ $? = 0 ] && pass "one resolution per fetch, connection pinned to it; internal answers refused" || fail "address pinning"
fi

echo "== Robots matcher =="
$PY - <<'PYEOF'
import importlib.util, sys
spec = importlib.util.spec_from_file_location("probe", "scripts/site_probe.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
R = m.Robots("User-agent: *\nDisallow: /private/\nAllow: /private/open\nDisallow: /*.pdf$\n\nUser-agent: GPTBot\nUser-agent: CCBot\nDisallow: /\n\nSitemap: https://x.example/s.xml\n")
cases = [("Googlebot", "/", True), ("Googlebot", "/private/x", False), ("Googlebot", "/private/open/y", True),
         ("Googlebot", "/a/file.pdf", False), ("Googlebot", "/a/file.pdf?x=1", True), ("GPTBot", "/", False),
         ("CCBot", "/anything", False), ("ClaudeBot", "/", True)]
ok = all(R.allowed(a, p) == want for a, p, want in cases) and R.sitemaps == ["https://x.example/s.xml"]
E = m.Robots("")
ok = ok and E.allowed("Googlebot", "/x")
sys.exit(0 if ok else 1)
PYEOF
[ $? = 0 ] && pass "robots: specific group, longest match, Allow tie, * and \$" || fail "robots matcher"

echo "== Public-repo hygiene =="
SCAN="SKILL.md references scripts tests"
hits=$(grep -rnE --exclude-dir=__pycache__ '/(U[s]ers|h[o]me|V[o]lumes)/[A-Za-z0-9_-]+|\.claude/pro[j]ects/-|/works[p]ace/' $SCAN)
[ -z "$hits" ] && pass "no private path shapes" || { echo "$hits"; fail "private path shape present"; }
# The private-name list is never committed (a published denylist is itself the leak).
# Terms: $SEO_PRIVATE_TERMS, else tests/private-terms.local (untracked). One per line.
tf=${SEO_PRIVATE_TERMS:-tests/private-terms.local}
if [ ! -s "$tf" ]; then
  if [ -n "${SEO_PRIVATE_TERMS:-}" ]; then fail "SEO_PRIVATE_TERMS set but $tf missing or empty"; else skip "private-name scan: no $tf (result is NOT a clean bill)"; fi
else
  found=0
  while IFS= read -r t; do t=${t%%#*}; t=$(echo "$t" | xargs); [ -z "$t" ] && continue
    h=$(grep -rliF --exclude-dir=__pycache__ --exclude="$(basename "$tf")" -- "$t" $SCAN); [ -n "$h" ] && { echo "  private name (masked) in: $h"; found=1; }
  done < "$tf"
  [ $found = 0 ] && pass "no private names (term list: $(grep -cvE '^\s*(#|$)' "$tf") terms)" || fail "private name present"
fi

echo; echo "PASS: $PASS  FAIL: $FAIL  SKIP: $SKIP"
[ "$FAIL" -eq 0 ]
