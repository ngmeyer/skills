# Sources

Search behaviour changes. Each claim the skill relies on is listed with where it comes from and when it was last checked. Re-check before relying on anything older than a year; if a source has moved, trust the current Google documentation over this file.

Last reviewed: 2026-11-30. Rows marked (live) were re-read at the source that day. The rest are long-standing documentation positions, or come from secondary reports of the source, and deserve a re-read first.

| Claim | Source |
|---|---|
| (live) Permanent redirects signal that the target is canonical; temporary redirects do not, and suit temporary moves | Google Search Central, "Redirects and Google Search" |
| (live) There is no limit on `<title>` length; the title link is truncated for display, and is built from several sources including the H1 | Google Search Central, "Influencing your title links in search results" |
| (live) Any number of H1 elements works | John Mueller, Google Search Central office hours |
| (live) Disavowing links flagged by tools "changes nothing"; the tool is for paid links that cannot be removed | Google SEO office hours, November 2022 |
| (live) Third-party spam or authority scores are not used by Google | Same |
| Google Search ignores llms.txt | Google statements, 2025 to 2026 |
| (live) Unused or retired structured data causes no problems and needs no removal | Google Search Central blog, "Changes to HowTo and FAQ rich results" (August 2023) and "Farewell, Sitelinks Search Box" (October 2024) |
| (live) HowTo rich results ended in September 2023 | Google Search Central blog, August 2023, updated September 2023 |
| (live) The sitelinks search box ended on 21 November 2024 | Google Search Central blog, October 2024 |
| (live) Course info, estimated salary, learning video, special announcement and vehicle listing results were phased out from June 2025; claim review is being phased out | Google Search Central blog, "Simplifying the search results page" (June 2025) |
| (live) Practice problem results were retired; Dataset markup is used only by Dataset Search | Google Search documentation changelog, November 2025 and January 2026 |
| (live) FAQ rich results stopped appearing on 7 May 2026 and the documentation was removed in June 2026 | Google Search documentation changelog, May and June 2026 |
| Self-serving reviews on `Organization` and `LocalBusiness` are not eligible for review stars | Google Search Central, review snippet guidelines |
| Structured data must describe content visible on the page | Google Search Central, structured data general guidelines |
| Core Web Vitals are LCP, INP and CLS; INP replaced FID in March 2024; thresholds 2.5 s, 200 ms and 0.1 at the 75th percentile | web.dev, "Web Vitals" |
| Google indexes the mobile version of a page | Google Search Central, mobile-first indexing |
| A page blocked by robots.txt can still be indexed without its content, and its noindex cannot be read | Google Search Central, "Block Search indexing with noindex" |
| A 5xx on robots.txt halts crawling; a 4xx is treated as no restrictions | Google Search Central, "How Google interprets the robots.txt specification" |
| `lastmod` is used when it is consistently and verifiably accurate | Google Search Central blog, "Sitemaps ping endpoint is going away" (June 2023) |
| (live) OpenAI: `OAI-SearchBot` (search), `GPTBot` (training), `ChatGPT-User` (user-requested fetch; robots.txt may not apply) | OpenAI, "Overview of OpenAI Crawlers" |
| Anthropic: `Claude-SearchBot` (search), `ClaudeBot` (training), `Claude-User` (user-requested fetch) | Anthropic crawler documentation |
| (live) Perplexity: `PerplexityBot` (search), `Perplexity-User` (user-requested fetch; generally ignores robots.txt) | Perplexity, "Perplexity Crawlers" |
| (live) `Google-Extended` is a robots.txt control token for training and non-Search grounding, not a crawler; it does not affect Search inclusion or ranking | Google, "Overview of the Google-Extended token" |
| E-E-A-T is a rater concept, not a single ranking factor; deceptive author identities are grounds for the lowest quality rating | Google Search Quality Rater Guidelines; "Creating helpful, reliable, people-first content" |

## What the seed prompt claimed that this skill changed

| Seed prompt | This skill | Reason |
|---|---|---|
| Titles over 600 pixels are a defect | Not a finding by length alone | No length limit exists; only display truncation |
| Report meta keywords still in place | Skip | Ignored; removing them changes nothing. The seed prompt's own rule was to skip what wastes time |
| Multiple H1 is a defect; header and footer headings must become `p` or `span` | Skip multiple H1; report a missing H1 | Google states the count does not matter |
| No 302 left in place | Report a 302 only on a permanent move or inside a chain | Temporary redirects are valid for temporary moves |
| robots.txt must let the AI crawlers through | Split by purpose; ask about search and user-fetch blocks; treat training as the owner's policy | The bots differ, and blocking training is a legitimate choice |
| Speed listed LCP and CLS | LCP, INP and CLS, field data first | INP has been a Core Web Vital since March 2024 |
| A named author with photo and bio is required; Google "calls that misleading" otherwise | A named, real author is a trust improvement; only a fake identity is deception | The rater guidelines penalise deception, not a missing photo |
| The audit cannot see current results or quick wins | Ask for the free Search Console Performance export and do the pass | The data is the owner's and costs nothing |
| A named crawler is required as input | Any export, or the bundled probe | Tool-neutral |
| Close by recommending a named paid product | Removed | An audit that ends in an advertisement is not advice |
