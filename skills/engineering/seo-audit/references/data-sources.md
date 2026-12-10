# Data sources

The audit is tool-neutral. Any source that yields the fields below works. When a field is missing, the check that needs it moves to "Could not check".

## Crawl data

Needed per URL: status code, indexability and its reason, title, meta description, H1, canonical, crawl depth, inbound internal links, response time. Needed per link: source, target, anchor, rel.

| Source | Notes |
|---|---|
| `scripts/site_probe.py` | Bundled, standard library only, raw HTML. Good to a few thousand URLs. Honors robots.txt as Googlebot would and records what it skipped. |
| A desktop or cloud crawler export | Use the pages export and the inlinks (all internal links) export. Turn JavaScript rendering on when links are built client-side, and ask for both raw and rendered data if the tool offers it. Column names differ by tool; map them to the fields above before counting. |
| The codebase | When present, it beats any crawl for the cause and the fix. Read the route that serves robots.txt, the sitemap generator, the layout that writes canonical and meta robots, and the JSON-LD components. Still crawl: the code says what should happen, the response says what does. |

Running the probe:

```bash
python3 scripts/site_probe.py https://www.example.com \
  --strategic / /services/roof-repair /pricing \
  --max-pages 500 --out ./seo-probe
```

- `site.json` holds every candidate list in full under `checks`, plus `robots_txt`, `sitemap`, `host_variants` and `unknown_url_probe`.
- `pages.csv` has one row per URL; `links.csv` one row per link.
- The probe identifies itself with a generic user agent and waits 0.2 s between requests. Raise `--delay` on a small server.
- The probe fetches only http(s) URLs on the audited host and its www twin. A redirect, sitemap entry or image that points anywhere else is recorded, not followed, so a hostile site cannot steer it at local files or internal addresses. Pass `--allow-host` for a second host you own (one that serves the sitemap, for example).
- On a direct connection the probe connects to the exact address it checked, so a name cannot answer the check with a public address and the connection with an internal one. Behind an HTTP proxy the proxy resolves the name; the proxy's own egress rules are then the guard.
- If the probe cannot reach the site, it says so and measures nothing. Report that; do not fall back to memory of the site.

## Search Console

| Report | Use |
|---|---|
| Indexing, Pages | Why each URL is or is not indexed. Export the table and the example URLs for each reason. |
| Performance, Search results | Queries and pages with clicks, impressions, CTR and position, 3 to 16 months. Source of quick wins. |
| Links | Top linked pages and linking sites. A first look at backlinks, free. |
| URL Inspection | The rendered HTML Google saw for one URL. The best check for JavaScript questions when no browser is available. |
| Core Web Vitals | Field data grouped by URL pattern. |
| Manual actions, Security issues | Check before anything else. A manual action outranks every technical finding. |
| Crawl Stats (Settings) | How Google's crawling met the server: response codes, response time, host status. |
| Search generative AI (Settings) | Whether the site is included in or excluded from AI Overviews and AI Mode. |
| Generative AI performance | Impressions in Google's AI features by page, country and device. |

In the Performance report, the branded queries filter separates people who already know the brand from people who do not. Quick wins come from the non-branded side. Query groups (in Insights) cluster variants of the same question.

## Speed

One PageSpeed Insights run per template is enough. Read the field-data section first; if it says there is not enough data, say so and treat the lab numbers as diagnostics only.

## When nothing can be fetched

If the site is unreachable from the environment and no export is supplied, stop after Phase 0 and return the list of what to export. An audit written from general knowledge of the platform is not an audit.
