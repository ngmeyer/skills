# The deliverable

One document, in this order. Write for an owner who will read the first screen and hand the table to whoever maintains the site.

## 1. Header

```
SEO audit: <site>            <date>
Evidence: live raw-HTML crawl (N URLs, capped: no) · Search Console Page indexing · no PageSpeed data · no codebase
Business: <what is sold, to whom, where>   [assumed / confirmed by owner]
Strategic pages: <list or template names>  [assumed / confirmed by owner]
Indexable: X of Y HTML pages fetched (+ N blocked by robots.txt and not fetched, R redirects, E errors)
```

## 2. The ten actions that pay the most

At most ten, one sentence each, most valuable first. Usually ten to twenty percent of the findings carry the result. If fewer than ten are worth doing, list fewer.

## 3. The table

| Priority | Issue | Why it matters | Exact fix | Example | Pages | Effort | Confidence |
|---|---|---|---|---|---|---|---|

- **Priority.** Sorted by business impact, then effort.
  - **P1:** a strategic page cannot be indexed or found, or a site-wide blocker.
  - **P2:** a strategic page is weakened (conflicting signals, poor internal links, duplicate titles, trust gaps a buyer would notice).
  - **P3:** hygiene with a plausible small effect.
  - **P4:** polish. Keep these to a short list at the end, or leave them out.
- **Issue.** The root cause, stated once.
- When the owner is not there to say whether a page is strategic or a block is deliberate, rank the finding as if the page matters, mark it as a question, and say what answer would lower it.
- **Why it matters.** For this business, in probabilities: "the page cannot appear in results while this is in place", "makes it less likely that…".
- **Exact fix.** What to change and where: the setting on the platform, or the file and line in the code. On a custom stack with no code access, name the template or the response and give the exact output it must produce (the tag, the header, the status code). Include the text to write when the fix is text.
- **Example.** One real URL you opened.
- **Pages.** A count from this run. "At least N" if the crawl was capped.
- **Effort.** S (minutes, one setting or line), M (a template change), L (new content or a build).
- **Confidence.** Proven (you saw it in the response), Likely (inferred from two signals), Unverified (a lead you could not confirm; say what would confirm it).

Example rows:

| Priority | Issue | Why it matters | Exact fix | Example | Pages | Effort | Confidence |
|---|---|---|---|---|---|---|---|
| P1 | Service page canonicalises to the homepage | Google is told to index the homepage instead, so this page is unlikely to appear for its own queries | In the service template, set `<link rel="canonical">` to the page's own URL | `/services/roof-repair` | 6 | S | Proven |
| P2 | Location pages are linked only from a search form | Crawlers do not submit forms, so they have no path to these pages | Add a plain HTML list of locations to `/locations` and link it from the footer | `/locations/leeds` | 14 | M | Proven for raw HTML; rendering not tested |

## 4. Questions for the owner

Everything only they can answer or supply: which of two conflicting numbers is true, who wrote an unsigned article, whether an AI-crawler block is intended, real profile URLs, a logo file, credentials.

## 5. Checked and sound

A short list of what was tested and passed, with the count (for example "5 of 5 pages indexable, real 404, single-hop redirects"). It tells the owner what not to spend time on, and it is evidence the audit looked.

## 6. Could not check

One line each: what was not checked, why, and the data that would close the gap. Typical entries: speed (no PageSpeed or field data), rendered HTML (no browser available), host variants (local or staging host), backlinks, Search Console Performance.

## 7. How to verify

For each P1 fix, the check that proves it worked: the command or tool, and the expected result. Example: `curl -sI <url>` shows no `X-Robots-Tag: noindex`; URL Inspection reports "URL is available to Google".

## 8. What this audit cannot decide

The Phase 9 section: quick wins, target keywords, competitors, backlinks, AI visibility, with a free or owned source for each. No named paid product as the required next step.

## Before sending

- Recount every number in the table against the data.
- Open every example URL once more.
- Search the draft for a promised outcome ("will rank", "guaranteed", "will increase traffic") and rewrite it as a likelihood.
- Search for anything invented: a bio, a name, a review, a statistic that is not on the site.
- Remove findings from the skip list.
- Tell the owner to fix a page once, then leave it about three months before judging the result.
