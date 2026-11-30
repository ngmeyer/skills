# Checks, by phase

Each check lists the evidence that proves it and a default priority. Priorities assume the affected page is strategic; drop one level for supporting pages and two for utility pages. The rubric is in [deliverable.md](deliverable.md).

Probe names in `code` are keys under `checks` in `site.json`.

## Phase 2: crawling and indexing

| Check | Evidence | Default |
|---|---|---|
| Manual action or security issue | Search Console, Manual actions and Security issues. Only the owner can see them: ask. If either is present, it is the audit's first line | P1 |
| Strategic page not indexable | `non_indexable_pages`, then open the URL. Record the cause: meta noindex, `X-Robots-Tag` header, canonical elsewhere, redirect, 4xx, 5xx, robots.txt | P1 |
| Share of indexable pages | `totals.indexable` over `totals.html_200`. State it; it is context, not a finding | n/a |
| robots.txt unreachable or 5xx | `robots_txt.status`. A 5xx makes Google stop crawling the site; a 4xx means no restrictions | P1 if 5xx |
| robots.txt blocks a search engine | `robots_txt.bots` for Googlebot and Bingbot | P1 |
| robots.txt blocks AI search or user-fetch bots | `robots_txt.bots`, purposes `ai_search` and `ai_user_fetch`. Ask whether it is intended; the cost is absence from AI answers | P2, as a question |
| robots.txt blocks AI training bots | Purpose `ai_training`. A policy choice. Report the state, recommend nothing | note |
| Crawler refused by user agent | `bot_user_agents_treated_differently`: a request claiming to be a crawler got a different status or body than a browser. A lead: sites that verify crawlers by IP refuse impostors. Ask the owner to check CDN and firewall bot rules | P1 if confirmed for a search engine |
| Snippet restrictions | `snippet_restricted_pages`: `nosnippet` or `max-snippet:0` on a strategic page removes its snippet and its use in Google's AI features | P2, as a question |
| Search generative AI control | A Search Console setting; "Exclude" removes the site from AI Overviews and AI Mode. Not visible to a crawl: ask | P2, as a question |
| The site is discoverable at all | For a new site or a new subdomain: is it linked from an already-indexed site the owner controls (the parent domain, for a subdomain), verified in Search Console and Bing Webmaster Tools, and is the sitemap submitted? A clean site nobody has announced is not crawled. Fetch the parent site and look for the link; ask about the rest | P1 on a new site |
| Live site matches the code | When auditing with the codebase: confirm a recent change is live (a string, an asset path) before citing file and line. If the deployed build is older, say so and audit the live response | note |
| No `Sitemap:` line | `robots_txt.sitemap_lines` | P3 |
| Sitemap lists redirected, broken or non-indexable URLs | `sitemap_urls_not_indexable` | P2 |
| Strategic page missing from the sitemap | `indexable_pages_missing_from_sitemap` against the strategic list | P2 |
| `lastmod` not real | Every value identical, or all equal to today, on a site that was not published that day. In the code, look for one constant or a build timestamp feeding every date. Google uses `lastmod` only when it is consistently accurate | P3 |
| Blocked by robots.txt and also noindex or canonicalised | A blocked page's tags are never read. Pick one mechanism | P2 |
| Host and protocol variants | `host_variants_answering_200_without_redirect` and `host_variants`: http and https, www and bare, each reaching the final URL in one permanent hop | P2 if chained |
| Redirect chains, and temporary redirects on permanent moves | `redirect_chains_or_temporary_redirects` | P2 on strategic targets |
| Soft 404 | `unknown_url_probe.soft_404`. Unknown URLs must answer 404 or 410. `internal_links_on_error_page` shows whether the error page leads anywhere useful beyond the menu | P2 |
| Trailing-slash twins | `trailing_slash_twins_answering_200`. The twin of a real URL should redirect to it or answer 404, not serve a second copy or an error page with status 200. Usually the same root cause as the soft 404: report once | P2 |
| Staging or duplicate hosts open to crawlers | Fetch the obvious candidates (`staging.`, `dev.`, `test.`, the platform's default domain) only if the owner names them or they appear in links or the sitemap. Otherwise ask | P1 if indexed |
| Content only after JavaScript | `pages_with_script_only_link_paths` and `thin_raw_html_under_100_words` are leads. Confirm with raw HTML against the rendered page, per template | P1 when strategic links or copy are missing from raw HTML |
| Search Console statuses | Strategic pages only. "Crawled, currently not indexed" points to quality or duplication. "Discovered, currently not indexed" points to weak internal links or crawl demand. "Alternate page with proper canonical tag" and "Page with redirect" are usually correct behaviour | by cause |
| Links a crawler cannot follow | `anchors_without_crawlable_href`: `<a>` with no real `href`. Navigation built on click handlers is invisible to crawlers | P1 when it is the path to strategic pages |
| Pagination | `paginated_pages_canonicalised_elsewhere`. Each page in a series keeps its own canonical; page 2 must not canonicalise to page 1 | P2 |
| Filters, sort orders, crawl budget | See [site-types.md](site-types.md). Crawl budget is a finding only at the scale Google names | by site type |
| Mobile parity | Google indexes the mobile version. Content, links and structured data must exist there | P1 if missing |
| hreflang | Only for multi-language or multi-country sites: return links in both directions, an `x-default`, and a correct `html lang` | P2 |
| `html lang` missing | `missing_html_lang` | P4 |

## Phase 3: internal linking

| Check | Evidence | Default |
|---|---|---|
| Links to redirects or errors | `internal_links_to_redirects_or_errors`: source, anchor, current URL, final URL. Fix the link at the source; do not rely on the redirect | P2, P1 if a strategic page is reached only this way |
| Nofollow on internal links | `internal_nofollow_links`. Group by target; a nav link repeats on every page and is one finding. P1 only when the nofollowed link is the sole path to strategic pages | P2 |
| Links to parameter, http or non-canonical URLs | `internal_links_with_tracking_params_or_http`, plus link targets whose canonical differs | P3 |
| Orphans | `orphans_in_sitemap_without_raw_html_inlinks`, plus Search Console URLs absent from the crawl. Find the cause before reporting (often a JavaScript-built listing) | P1 or P2 |
| Depth | `deep_pages_over_3_clicks`. More than three clicks from the homepage is a heuristic, not a rule: report it for strategic pages | P2 |
| Strategic page not linked from the homepage or site menu | `strategic_pages[].linked_from_homepage` and `inlink_sources`. The homepage and menu say what the site thinks matters; a money page absent from both is under-linked whatever its inlink count | P2 |
| Few inbound links to a strategic page | `inlinks` in `pages.csv`. For each, propose three to five source pages on the same topic and the sentence where the link goes | P2 |
| Generic or empty anchors | `generic_or_empty_anchors`. Report those pointing at strategic pages | P3 |

Anchor guidance: describe the target in the words a searcher would use. Do not give two different pages the same anchor. Vary naturally; do not paste one exact-match phrase into every link.

## Phase 4: on-page, template by template

| Check | Evidence | Default |
|---|---|---|
| Title missing or duplicated | `missing_title`, `duplicate_titles` | P2 |
| Title vague, or the subject buried | Read it. Give the replacement text | P3 |
| H1 missing on a template | `missing_h1`. Give the text and the tag | P3 |
| Meta description missing or duplicated on strategic pages | `missing_meta_description`, `duplicate_meta_descriptions` | P4 |
| Parameter URLs indexable without a canonical | `indexable_parameter_urls_without_canonical`: `?redirectTo=`, `?source=` and similar twins that neither canonicalise nor carry noindex | P3, P2 when they are many |
| Duplicate or near-duplicate pages | Same title, H1 and body across URLs with no canonical between them | P2 |
| Thin pages | Read the page against its query. The probe's word count is a lead only | P2 |
| Broken or empty images | `broken_or_empty_images`: an image URL that errors or returns no bytes. On a product template this is a sales problem before it is a search one | P2 |
| Images, polish | Missing `alt` (`images_missing_alt`), files far heavier than displayed | P4 |

For each template, write the structure once: the title pattern, the H1, and what the first screen must say.

## Phase 5: speed and mobile

Requires PageSpeed Insights output or field data. Without either, write one line under "Could not check" and move on.

- Core Web Vitals are LCP, INP and CLS. "Good" is LCP at or under 2.5 s, INP at or under 200 ms, CLS at or under 0.1, at the 75th percentile of real users.
- Prefer field data (the Chrome UX Report section of PageSpeed Insights, or Search Console's Core Web Vitals report). Lab data explains a field problem; it does not replace it.
- One line per opportunity, naming the file or element at fault: the render-blocking stylesheet, the unoptimised hero image, the third-party script.
- Never write "the site is slow". Never quote a number you did not measure.
- Two things the crawl does prove without speed data: `missing_viewport_meta` (the page will not fit a phone screen; P2 when it is every template) and `uncompressed_html_over_2kb` (text sent without compression; P3). Report them as what they are, not as speed scores.
- Mobile: how each template displays, whether tap targets and text are usable, whether anything is hidden that desktop shows.

## Phase 6: structured data

See [structured-data.md](structured-data.md). Checks: `jsonld_parse_errors` (P2 on strategic templates), missing markup on product, article and breadcrumb templates (P3), self-serving ratings (P3), ratings with no visible reviews on the page (P2: a guideline violation).

## Phase 7: trust (E-E-A-T)

E-E-A-T is how Google's quality raters describe trust. It is not a single ranking factor, and markup does not create it. Read the pages; report what a sceptical buyer would notice.

| Check | Default |
|---|---|
| About page names a real person or company, with a place and a current year | P2 |
| Contact, legal and privacy pages exist and are linked from the menu or footer | P2 |
| Each article has a named author with a bio that says why they are credible on the topic. "The editorial team" is a gap. A made-up author or an AI-generated headshot is deception: ask for the real one | P2, P1 on health, money or legal topics |
| Publish and update dates are visible | P3 |
| Numbers agree across pages (founding year, customer count, years of experience) | P2 |
| Links to social profiles work | P4 |
| Comparison and "best of" pages state how the comparison was done: criteria, sources, date, affiliate links disclosed | P2 |
| Real customer reviews are shown, or there is a plan for where they come from | P3 |
| First-hand evidence: original photos, the site's own numbers, things only someone who did the work could write | P2 |
| Health, money or legal topics: a qualified, named reviewer | P1 |

Spam-policy screen. These are risks to raise, with the evidence, not verdicts:

| Pattern | What it looks like |
|---|---|
| Scaled content abuse | Many pages that restate common knowledge, or one page per phrasing of a question, produced to rank rather than to help |
| Doorway pages | Near-identical pages per city or keyword that funnel to one destination |
| Site reputation abuse | Third-party content hosted to trade on the site's standing |
| Expired domain abuse | A bought domain whose old reputation has nothing to do with its new content |
| Cloaking or hacked content | Crawlers served different content than visitors. Compare the bot user-agent responses with the browser response |

Whatever only the owner can supply goes in "Questions for the owner". Do not draft a bio, a credential or a testimonial as a placeholder.
