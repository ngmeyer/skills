# The skip list

Do not report these as findings. Each one costs the owner time and moves nothing. If the owner asks about one, answer in a sentence and cite the reason. Sources are in [sources.md](sources.md).

| Skip | Why |
|---|---|
| Keyword density, "content scores", readability grades | Third-party metrics. Search engines do not use them. |
| "Toxic link" cleanups and disavow files | Google ignores most spam links by itself. Disavow is for links the site paid for and cannot get removed, or for a manual action. |
| Third-party "spam score" or "authority score" as a problem | Tool metrics, not search-engine signals. Usable for comparing sites, not as a finding. |
| A missing llms.txt | A proposed convention. Google states that Search ignores it. An existing one is harmless: do not ask for its removal either. |
| Meta keywords present | Ignored for ranking. Removing the tag changes nothing. |
| More than one H1, or headings "out of order" | Google states that any number of H1s works. A *missing* H1 on a template is still worth one line, because the H1 is one source of the title link. |
| Title "too long" as an error | There is no length limit, only truncation on display. Report a title only when it is missing, duplicated, vague, or hides the page's subject at the end. |
| Meta description length | Not a ranking factor, and Google often rewrites it. Report missing or duplicated descriptions on strategic pages only, as low priority. |
| Resubmitting the sitemap | Submitting once is enough. |
| Structured data for retired rich results (FAQ, HowTo, sitelinks search box and others) | Harmless and unused by Google. Do not recommend adding it for a visual result that no longer exists, and do not demand its removal. |
| Removing every 302 | A temporary redirect is correct when the move is temporary. Report a 302 only where the move is permanent, or where it sits inside a chain. |
| Exact word counts as "thin content" | Thin means the page does not answer its query, not that it is short. Judge by reading it. |
| "Chunking" content or rewriting it "for AI" | Google lists both as things to ignore. There is no ideal page length |
| Special AI files or markup, FAQ blocks or author boxes added "for AI citations" | Google uses none of them for its AI features, and studies of cited pages found no benefit. An author byline is still a trust improvement for readers |
| Buying or seeding "mentions" | Google lists it as ineffective, and it runs into the spam policies |
| A separate page for every variation of a query | Google classes this as scaled content abuse |
| A tool's health score, or its severity labels | Google's advice on audits: do not follow tools blindly. Rank by impact on this site |
| A high 404 count after content was removed | Expected. Only an unexplained rise is a finding |
| Crawl budget on a small site | Google's guide applies from roughly ten thousand fast-changing pages or a million pages |
| hreflang on a single-language site | Does not apply |
| Non-indexed legal, cart, account, search-result and parameter URLs | Expected. A noindex on a legal page is a choice, not a defect. |

## Cannibalization

Flag it only when two pages target the same intent **and** the same angle: two pages a searcher would treat as interchangeable. A how-to and a buyer's round-up on the same keyword family serve different intents and are not a finding. When it is real, name both URLs, the shared intent, and which page should keep the query.
