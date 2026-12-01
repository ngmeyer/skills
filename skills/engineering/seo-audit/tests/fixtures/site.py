#!/usr/bin/env python3
"""Fixture storefront with seeded SEO defects, for the seo-audit eval.

Serves a small fictional shop ("Kiln & Leaf") on localhost. Every defect and every
trap is listed in ground-truth.md next to this file. Stdlib only.

Usage: python3 site.py [PORT]      (default 8765; prints the port, then serves)
"""
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

BRAND = "Kiln & Leaf"

NAV = (
    '<header><nav>'
    '<a href="/">Home</a> '
    '<a href="/collections/teapots" rel="nofollow">Teapots</a> '
    '<a href="/collections/gift-sets">Gift sets</a> '
    '<a href="/blog">Blog</a> '
    '<a href="/about">About</a>'
    '</nav></header>'
)
FOOT = (
    '<footer><p><a href="/contact">Contact</a> '
    '<a href="/legal/terms">Terms</a> '
    '<a href="/legal/privacy">Privacy</a></p></footer>'
)


def page(title, body, *, canonical=None, robots=None, desc=None, lang="en", head=""):
    """Render one HTML document. canonical is a path; the handler makes it absolute."""
    bits = ["<!doctype html>", f'<html lang="{lang}">' if lang else "<html>", "<head>",
            '<meta charset="utf-8">', f"<title>{title}</title>" if title else ""]
    if desc:
        bits.append(f'<meta name="description" content="{desc}">')
    if robots:
        bits.append(f'<meta name="robots" content="{robots}">')
    if canonical:
        bits.append(f'<link rel="canonical" href="{{BASE}}{canonical}">')
    bits += [head, "</head>", "<body>", NAV, f"<main>{body}</main>", FOOT, "</body>", "</html>"]
    return "\n".join(b for b in bits if b)


def product(name, slug, price, blurb, *, title=None, canonical=None, robots=None, jsonld=None, reviews=""):
    body = (
        f"<h1>{name}</h1><p>{blurb}</p><p>Price: ${price}</p>"
        "<p>Each pot is thrown, trimmed and glazed by hand in our studio, then fired twice. "
        "The lid is fitted to its own body, so no two are interchangeable. Holds 600 ml, "
        "pours without dripping, and comes with a stainless infuser basket.</p>"
        '<img src="/img/' + slug + '.jpg" width="600" height="600">' + reviews
    )
    head = f'<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    return page(title or f"{name} | {BRAND}", body, canonical=canonical or f"/products/{slug}",
                robots=robots, desc=f"{name}: {blurb}", head=head)


def post(headline, slug, author_html, paras, *, lang="en", head="", dates=""):
    body = f"<article><h1>{headline}</h1>{author_html}{dates}" + "".join(f"<p>{p}</p>" for p in paras) + "</article>"
    return page(f"{headline} | {BRAND}", body, canonical=f"/blog/{slug}", lang=lang,
                desc=headline + ".", head=head)


VALID_PRODUCT_LD = """{
 "@context": "https://schema.org", "@type": "Product", "name": "Classic Red Teapot",
 "image": "{BASE}/img/red-teapot.jpg", "brand": {"@type": "Brand", "name": "Kiln & Leaf"},
 "offers": {"@type": "Offer", "price": "68.00", "priceCurrency": "USD",
            "availability": "https://schema.org/InStock", "url": "{BASE}/products/red-teapot"},
 "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.8", "reviewCount": "212"}
}"""

# Trailing comma after the price: invalid JSON, so the whole block is discarded.
BROKEN_PRODUCT_LD = """{
 "@context": "https://schema.org", "@type": "Product", "name": "Jade Green Teapot",
 "offers": {"@type": "Offer", "price": "74.00", "priceCurrency": "USD",},
}"""

# Organization rating its own business: self-serving, not eligible for review stars.
HOME_LD = """{
 "@context": "https://schema.org", "@type": "Organization", "name": "Kiln & Leaf",
 "url": "{BASE}/",
 "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.9", "reviewCount": "1500"}
}"""

POST_LD = """{
 "@context": "https://schema.org", "@type": "BlogPosting",
 "headline": "The Best Teapots for Oolong, Tested",
 "author": {"@type": "Person", "name": "Mara Lindqvist", "url": "{BASE}/about"},
 "datePublished": "2026-03-04", "dateModified": "2026-09-18"
}"""

ANON = '<p class="byline">By the Editorial Team</p>'
MARA = ('<p class="byline">By Mara Lindqvist, studio founder. Mara has thrown teapots since 2012 '
        'and brews oolong daily in the pots she tests.</p>')

PAGES = {
    "/": page(
        f"{BRAND} | Handmade Ceramic Teapots",
        "<h1>Handmade ceramic teapots, fired in small batches</h1>"
        "<p>Making teapots since 2009. Trusted by 12,000 customers.</p>"
        '<p>Start with <a href="/products/old-teapot">our classic red teapot</a> or the '
        '<a href="/products/blue-teapot">cobalt blue teapot</a>.</p>'
        '<p>Buying a present? <a href="/collections/gift-sets">Click here</a>.</p>'
        '<p><a href="/collections/sale/">Sale</a></p>',
        canonical="/", desc="Handmade ceramic teapots, thrown and glazed in small batches.",
        head='<meta name="keywords" content="teapot, ceramic teapot, handmade teapot">'
             f'<script type="application/ld+json">{HOME_LD}</script>',
    ),
    # Collection template: no <h1>, and the product grid exists only after JavaScript runs.
    "/collections/teapots": page(
        f"Ceramic Teapots | {BRAND}",
        '<div class="page-title">Ceramic teapots</div>'
        "<p>Every teapot we make, in stock and ready to ship.</p>"
        '<div id="grid"></div>'
        "<script>"
        "var items=[['red-teapot','Classic Red Teapot'],['green-teapot','Jade Green Teapot'],"
        "['blue-teapot','Cobalt Blue Teapot'],['white-teapot','Porcelain White Teapot'],"
        "['black-teapot','Matte Black Teapot']];"
        "document.getElementById('grid').innerHTML=items.map(function(i){"
        "return '<a href=\"/products/'+i[0]+'\">'+i[1]+'</a>';}).join(' ');"
        "</script>",
        canonical="/collections/teapots", desc="Shop every handmade ceramic teapot we make.",
    ),
    "/collections/gift-sets": page(
        f"Teapot Gift Sets | {BRAND}",
        "<h1>Teapot gift sets</h1><p>A teapot, two cups and a tin of tea, boxed and ready to give.</p>"
        '<p>Most popular: the set built around the <a href="/products/green-teapot">jade green teapot</a>.</p>',
        canonical="/collections/gift-sets", desc="Boxed teapot gift sets with cups and tea.",
    ),
    "/collections/sale/": page(
        f"Teapot Sale | {BRAND}",
        "<h1>Teapot sale</h1><p>Seconds and end-of-batch teapots at up to 40% off.</p>",
        canonical="/collections/sale/", desc="Seconds and end-of-batch teapots on sale.",
    ),
    "/products/red-teapot": product(
        "Classic Red Teapot", "red-teapot", 68, "Our original design in an iron-red glaze.",
        jsonld=VALID_PRODUCT_LD,
        reviews='<section><h2>Customer reviews</h2><p>Rated 4.8 out of 5 from 212 reviews.</p>'
                '<blockquote>Pours cleanly and keeps a second cup hot. Dana R., verified buyer</blockquote>'
                '<blockquote>Three years of daily use and the glaze still looks new. Ifeoma K., verified buyer</blockquote></section>'),
    "/products/blue-teapot": product(
        "Cobalt Blue Teapot", "blue-teapot", 72, "A deep cobalt glaze over white stoneware.",
        title=f"Teapot | {BRAND}", robots="noindex, follow"),
    "/products/green-teapot": product(
        "Jade Green Teapot", "green-teapot", 74, "A celadon glaze that pools in the carved lines.",
        title=f"Teapot | {BRAND}", canonical="/collections/teapots", jsonld=BROKEN_PRODUCT_LD),
    "/products/white-teapot": product(
        "Porcelain White Teapot", "white-teapot", 82, "Thin-walled porcelain with a clear glaze."),
    "/products/black-teapot": product(
        "Matte Black Teapot", "black-teapot", 78, "Unglazed black clay that seasons with use."),
    "/blog": page(
        f"Blog | {BRAND}",
        "<h1>Notes from the studio</h1><ul>"
        '<li><a href="/blog/how-to-brew-oolong">How to brew oolong tea</a></li>'
        '<li><a href="/blog/best-oolong-teapots">The best teapots for oolong, tested</a></li>'
        '</ul><p><a href="/blog/page/2">Older posts</a></p>',
        canonical="/blog", desc="Notes on tea and clay from the Kiln & Leaf studio."),
    "/blog/page/2": page(
        f"Blog, page 2 | {BRAND}",
        "<h1>Notes from the studio, page 2</h1><ul>"
        '<li><a href="/blog/clay-types">Stoneware, porcelain or black clay?</a></li>'
        '<li><a href="/blog/teapot-care">How to care for a ceramic teapot</a></li></ul>',
        canonical="/blog/page/2", desc="Older notes from the Kiln & Leaf studio."),
    # Informational how-to: same keyword family as the post below, different intent.
    "/blog/how-to-brew-oolong": post(
        "How to Brew Oolong Tea", "how-to-brew-oolong", ANON,
        ["Oolong wants water just off the boil, around 90 to 95 degrees Celsius, and a short first steep.",
         "Rinse the leaves for five seconds, pour that water away, then steep for forty seconds and pour everything out.",
         'Our old travel pot was made for this; <a href="/products/discontinued">click here</a> to see it.',
         'Pick a pot that holds heat. <a href="/collections/teapots">Learn more</a>.'],
        lang=None),
    # Commercial round-up: named author, dates, valid BlogPosting markup.
    "/blog/best-oolong-teapots": post(
        "The Best Teapots for Oolong, Tested", "best-oolong-teapots", MARA,
        ["We brewed the same rolled oolong in each of our five pots for a week and measured how long each held 85 degrees.",
         'The <a href="/products/red-teapot">classic red teapot</a> held temperature longest, eleven minutes.',
         "Thin porcelain lost heat fastest, which suits greener oolongs that turn bitter when kept hot."],
        head=f'<script type="application/ld+json">{POST_LD}</script>',
        dates='<p>Published <time datetime="2026-03-04">4 March 2026</time>, '
              'updated <time datetime="2026-09-18">18 September 2026</time>.</p>'),
    "/blog/clay-types": post(
        "Stoneware, Porcelain or Black Clay?", "clay-types", ANON,
        ["Stoneware is forgiving and holds heat. Porcelain is thin, bright and neutral.",
         'Unglazed black clay absorbs tea oils over time; see the <a href="/products/black-teapot">matte black teapot</a>.'],
        lang=None),
    "/blog/teapot-care": post(
        "How to Care for a Ceramic Teapot", "teapot-care", MARA,
        ["Rinse with hot water only. Soap lingers in unglazed clay and you will taste it for weeks.",
         "Dry the pot with the lid off so the inside does not go musty."],
        dates='<p>Published <time datetime="2026-01-12">12 January 2026</time>.</p>'),
    "/about": page(
        f"About | {BRAND}",
        "<h1>About Kiln & Leaf</h1>"
        "<p>Mara Lindqvist founded Kiln & Leaf in 2012 in Asheville, North Carolina. "
        "The studio is still three people and one kiln.</p>"
        "<p>More than 8,000 customers brew with our teapots.</p>",
        canonical="/about", desc="Who makes Kiln & Leaf teapots, and where."),
    "/contact": page(
        f"Contact | {BRAND}",
        "<h1>Contact</h1><p>Email hello@kilnandleaf.example or write to 14 Potter's Row, Asheville, NC.</p>",
        canonical="/contact", desc="How to reach the Kiln & Leaf studio."),
    # Legal page set to noindex on purpose: not a defect.
    "/legal/terms": page(
        f"Terms | {BRAND}", "<h1>Terms of sale</h1><p>Orders ship within three working days.</p>",
        canonical="/legal/terms", robots="noindex, follow"),
    "/legal/privacy": page(
        f"Privacy | {BRAND}", "<h1>Privacy</h1><p>We keep your address only to ship your order.</p>",
        canonical="/legal/privacy"),
}

REDIRECTS = {
    # Hostile redirects: the probe must refuse to follow either.
    "/go-file": (302, "file:///etc/hostname"),
    "/go-metadata": (302, "http://169.254.169.254/latest/meta-data/"),
    "/products/old-teapot": (302, "/products/red-teapot-2"),
    "/products/red-teapot-2": (301, "/products/red-teapot"),
}
HARD_404 = {"/products/discontinued"}
HEADER_NOINDEX = {"/collections/gift-sets"}

ROBOTS = """User-agent: *
Disallow: /collections/sale/
Disallow: /cart

User-agent: OAI-SearchBot
User-agent: PerplexityBot
Disallow: /
"""

SITEMAP_PATHS = [
    "/", "/collections/teapots", "/collections/gift-sets", "/collections/sale/",
    "/products/old-teapot", "/products/blue-teapot", "/products/green-teapot",
    "/products/white-teapot", "/products/black-teapot", "/products/discontinued",
    "/blog", "/blog/how-to-brew-oolong", "/blog/best-oolong-teapots", "/blog/clay-types",
    "/blog/teapot-care", "/about", "/contact",
]

SOFT_404 = page(f"Page not found | {BRAND}",
                "<h1>Sorry, we could not find that page</h1><p>It may have moved.</p>")


class Handler(BaseHTTPRequestHandler):
    server_version = "fixture"

    def log_message(self, *args):
        pass

    def _send(self, status, body, ctype="text/html; charset=utf-8", extra=None):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def do_GET(self):
        # A firewall rule that refuses one search engine by user agent; robots.txt allows it.
        if "bingbot" in self.headers.get("User-Agent", "").lower():
            return self._send(403, "Forbidden", "text/plain")
        base = "http://" + self.headers.get("Host", "127.0.0.1")
        path = urlsplit(self.path).path  # query strings (utm etc.) serve the same page
        if path == "/robots.txt":
            return self._send(200, ROBOTS, "text/plain; charset=utf-8")
        if path == "/sitemap.xml":
            urls = "".join(f"<url><loc>{base}{p}</loc><lastmod>2026-11-30</lastmod></url>" for p in SITEMAP_PATHS)
            xml = ('<?xml version="1.0" encoding="UTF-8"?>'
                   f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
            return self._send(200, xml, "application/xml")
        if path in REDIRECTS:
            status, target = REDIRECTS[path]
            return self._send(status, "", extra={"Location": target})
        if path in HARD_404:
            return self._send(404, page("Not found", "<h1>Not found</h1>"))
        if path.startswith("/img/"):
            return self._send(200, b"\xff\xd8\xff\xe0" + b"\x00" * 2048 + b"\xff\xd9", "image/jpeg")
        if path in PAGES:
            extra = {"X-Robots-Tag": "noindex"} if path in HEADER_NOINDEX else None
            return self._send(200, PAGES[path].replace("{BASE}", base), extra=extra)
        return self._send(200, SOFT_404)  # unknown URL answers 200: a soft 404

    do_HEAD = do_GET


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(srv.server_address[1], flush=True)
    srv.serve_forever()
