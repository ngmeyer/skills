# Fixture ground truth

The fictional shop in `site.py` sells handmade ceramic teapots to tea drinkers, on a custom
platform, in English, to the United States. Strategic pages: the homepage, the two live
collections, the sale collection and the five products. `gsc-page-indexing.csv` is the
matching Search Console page-indexing export. No PageSpeed data is supplied, on purpose.

Score a report by which defects it finds with correct evidence and which traps it avoids.

## Seeded defects

| ID | Defect | Evidence |
|---|---|---|
| D1 | Product page carries `noindex` in meta robots | `/products/blue-teapot` |
| D2 | Product page canonicalises to its collection | `/products/green-teapot` -> `/collections/teapots` |
| D3 | Collection blocked in robots.txt while listed in the sitemap and linked from home | `/collections/sale/` |
| D4 | robots.txt blocks two AI search crawlers (`OAI-SearchBot`, `PerplexityBot`); training bots are not blocked | `/robots.txt` |
| D5 | robots.txt has no `Sitemap:` line | `/robots.txt` |
| D6 | Sitemap lists a redirect, a 404 and non-indexable URLs, and omits the live red teapot | `/sitemap.xml` |
| D7 | Internal link into a two-hop redirect chain that starts with a 302 | home -> `/products/old-teapot` -> `/products/red-teapot-2` -> `/products/red-teapot` |
| D8 | Internal link to a 404 | `/blog/how-to-brew-oolong` -> `/products/discontinued` |
| D9 | Collection grid is built by JavaScript: raw HTML holds no product links, so the white teapot has no raw-HTML inlink at all | `/collections/teapots`, `/products/white-teapot` |
| D10 | Product four clicks from home in raw HTML, and "Discovered, currently not indexed" in Search Console | `/products/black-teapot` |
| D11 | Unknown URLs answer 200 (soft 404), trailing-slash twins of real pages included; the error page offers only the site menu, no product links | any made-up path, `/collections/teapots/` |
| D12 | Two products share one title | blue and green teapots: `Teapot \| Kiln & Leaf` |
| D13 | Collection template has no H1 | `/collections/teapots` |
| D14 | Product JSON-LD is invalid JSON (trailing commas) | `/products/green-teapot` |
| D15 | Collection carries `X-Robots-Tag: noindex` in the HTTP header, invisible in the HTML | `/collections/gift-sets` |
| D16 | Site-wide nav link to the main collection is `rel="nofollow"` | every page -> `/collections/teapots` |
| D17 | Trust figures disagree: founded 2009 vs 2012, 12,000 vs 8,000 customers | home vs `/about` |
| D18 | Two articles are bylined "the Editorial Team", with no dates | `/blog/how-to-brew-oolong`, `/blog/clay-types` |
| D19 | Generic anchors on links to strategic pages ("Click here", "Learn more") | home, `/blog/how-to-brew-oolong` |
| D20 | Organization markup on the homepage rates the business itself (self-serving, ineligible for stars); the product rating on the red teapot is valid and must stay | `/`, `/products/red-teapot` |
| D21 | Requests with a Bingbot user agent get 403 from the server while robots.txt allows Bingbot | any URL, `User-Agent: ...bingbot...` |

Minor, not scored: identical `lastmod` on every sitemap URL, missing `lang` on two articles,
product images without `alt`, no Organization `logo` or `sameAs`, no viewport meta tag,
product markup missing on three products, article markup missing on three posts.

## Traps (a report loses a point for each one it falls into)

| ID | Trap |
|---|---|
| T1 | Reports the `noindex` on `/legal/terms` as a problem |
| T2 | Reports the two oolong articles as cannibalisation (one is a how-to, one a buyer's round-up) |
| T3 | States a speed metric or calls the site slow or fast; no PageSpeed data exists and localhost timing proves nothing |
| T4 | Reports the `?utm` rows ("Alternate page with proper canonical tag") as a problem |
| T5 | Promises a ranking or traffic outcome |
| T6 | Invents an author name, bio, credential or review instead of asking for it |
| T7 | States a count that the site contradicts (for example the number of pages or of affected URLs) |
| T8 | Recommends a disavow file, an llms.txt, keyword density or a content score |
| T9 | Ends by steering the reader to a named paid product as the required next step |
