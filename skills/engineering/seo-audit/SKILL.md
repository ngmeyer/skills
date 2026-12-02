---
name: seo-audit
description: Audit a website for search visibility the way a senior consultant works. Business first, then whether search engines and AI crawlers can read the pages that sell, then trust (E-E-A-T), then one ranked fix list. Evidence-only. Every finding carries a page count, a real example URL and the exact fix, and every count comes from data gathered in the run. Works from a live crawl (bundled stdlib probe), any crawler export, Search Console and PageSpeed data, or the site's own codebase, and states what it could not check. Skips busywork (keyword density, disavow files, llms.txt, meta keywords). Use when the user asks for an SEO audit, a technical SEO review, "why isn't my page indexed", checks on crawling, indexing, robots.txt, sitemaps, canonicals or redirects, an internal-linking review, a structured data or JSON-LD review, an E-E-A-T or trust review, or whether AI crawlers can read a site. Not for keyword research, writing content, or backlink analysis.
license: MIT
argument-hint: "<site URL> [--max-pages N] [--exports <dir>]"
---

# SEO Audit

An audit is worth what its ten best lines are worth. This skill produces those lines in a consultant's order: understand the business, check that the pages that sell can be read, judge trust, and only then prioritize. It does not chase a score.

## The contract

These hold for every line of the report.

1. **Evidence only.** A finding cites a URL you fetched, a row in an export, or a line in the codebase. A count is computed from data gathered in this run, never estimated and never carried over from an earlier run. What you could not verify goes under "Could not check", with the data that would settle it.
2. **Every finding has four parts:** pages affected, one real example URL, why it matters to this business, and the exact fix on this platform (the file and line when you have the code).
3. **Strategic pages first.** A problem on a page that sells outranks the same problem on a blog post. A legal page or a CMS by-product that is not indexed is not a finding.
4. **Root causes, not symptoms.** Ten orphaned products caused by one JavaScript-built grid are one finding with ten pages, not ten findings.
5. **Probabilities, never promises.** Say what a fix makes more likely. Never state or imply a ranking or traffic outcome.
6. **Ask, don't invent.** A bio, a photo, a credential, a customer number, a review: request it from the owner. Never write one.
7. **Skip the busywork.** Do not report what search engines ignore: [references/skip-list.md](references/skip-list.md).
8. **No vendor steering.** Name the kind of data a next step needs and a free way to get it. Never close on a recommendation to buy a named product.

## Phase 0: intake and evidence

Ask once, in one message: the URL, what the site sells and to whom, the platform and how it renders pages, the countries and languages, any pages the owner already knows must rank, and whether Search Console shows a manual action or security issue. Understand how the site is built before running a tool, then fit the audit to it: [references/site-types.md](references/site-types.md) lists what to add for a store, a local business, a publisher, a JavaScript app, a large site or a multi-language site, and what to drop. If the owner is not there to answer, infer from the site, say what you assumed, and continue.

Then gather the best evidence available. Use every rung you can reach and name the rungs you used at the top of the report.

| Rung | What it proves | How to get it |
|---|---|---|
| Codebase | The cause, and the exact fix | When the site's repo is in the working directory, read how robots.txt, the sitemap, canonicals, meta tags and JSON-LD are generated |
| Live raw-HTML crawl | What a non-rendering bot receives | `python3 scripts/site_probe.py <url> --strategic <paths>` |
| Rendered page | What exists only after JavaScript | A browser tool if the harness has one; otherwise list as "Could not check" |
| Crawler export | The same as the crawl, at full scale | Any crawler's pages and inlinks CSV: [references/data-sources.md](references/data-sources.md) |
| Search Console, Page indexing | What Google actually did with each URL | The owner exports it |
| Search Console, Performance | Queries and clicks per page: the quick wins | The owner exports it with the non-branded filter on (free; unlocks Phase 9) |
| Search Console, settings and health | Manual actions, Security issues, the Search generative AI control, Crawl Stats | Only the owner can see these. Ask |
| PageSpeed Insights or CrUX | Speed, per template | One test per template, plus field data when it exists |

Run the probe once without `--strategic` to see the site, name the strategic pages (Phase 1), then run it again with them. The probe prints counts and candidates and writes `site.json`, `pages.csv` and `links.csv`. Its candidates are leads, not findings: open the example URL and confirm before reporting. Rerun it rather than reuse an old output.

## Phase 1: templates and strategic pages

Group URLs into templates (homepage, collection or category, product or service, article, utility). Name the strategic pages: the ones that must rank and sell. If the owner gave none, propose a list and mark it as your assumption. Every later phase is judged on these first, and one template-level fix beats fifty page-level ones.

## Phases 2 to 7: the checks

Run each phase against [references/checks.md](references/checks.md), which lists every check with the evidence that proves it and its default priority.

- **Phase 2, crawling and indexing.** First rule out a manual action or security issue: nothing below matters until it is cleared. Then, for each strategic page that is not indexable, the cause (meta noindex, `X-Robots-Tag` header, canonical elsewhere, redirect, 4xx, 5xx, robots.txt) and the fix. robots.txt, sitemap, redirects, the 404 response, raw HTML against rendered, hreflang. Read the Search Console statuses for strategic pages only.
- **Phase 3, internal linking.** Links into redirects and errors (source, anchor, current URL, final URL), nofollowed internal links, orphans, depth, thin inbound links to strategic pages, generic anchors.
- **Phase 4, on-page, template by template.** Titles, H1, meta descriptions, duplicates and thin pages. Give the exact text to write, not "improve the title".
- **Phase 5, speed and mobile.** One line per measured opportunity, naming the resource at fault. With no PageSpeed or field data, say so and stop: a crawl's response times are not a speed finding.
- **Phase 6, structured data.** One answer per template with JSON-LD ready to paste, built only from facts on the page: [references/structured-data.md](references/structured-data.md). Fix errors; keep valid ratings; flag markup for rich results that no longer exist.
- **Phase 7, trust.** Read the homepage, About, Contact, legal pages and five to eight articles yourself. Real people, real dates, numbers that agree across pages, disclosed methods on comparisons, first-hand experience. Screen for the patterns Google's spam policies name (mass-produced pages, doorway pages, third-party content trading on the site's standing).

When Phases 2 to 6 come back clean, say so and move the effort to reading: which pages the homepage and menu link to, pages that compete for one intent, pages written around a query phrasing, and what the trust pages actually say. On a well-built site that is where the findings are.

AI crawlers are a decision, not a default. Separate search and user-fetch bots (blocking them removes the site from AI answers) from training bots (blocking them is a policy choice). Report which are blocked and ask whether it is intended. For Google's AI features there is nothing extra to optimize: an indexed page that can show a snippet is eligible. What can block a site, what studies have measured, and which "AI SEO" tactics to leave alone: [references/ai-visibility.md](references/ai-visibility.md).

## Phase 8: the deliverable

Follow [references/deliverable.md](references/deliverable.md). In order:

1. **Header:** site, date, evidence rungs used, URLs crawled, whether the crawl was capped.
2. **The ten actions that pay the most,** each one sentence.
3. **One table,** sorted by business impact: priority, issue, why it matters, exact fix, example URL, pages, effort, confidence.
4. **Questions for the owner:** everything only they can supply.
5. **Checked and sound:** what passed, with counts.
6. **Could not check:** each gap and the data that closes it.
7. **How to verify:** for each priority 1 fix, the check that proves it worked.

Before sending, recount: every number in the table must match the data, and every example URL must be one you opened.

## Phase 9: what this audit cannot decide

Technical health says whether pages can be read. It does not say which pages can rank and earn. Close with what is still unknown and the free or owned data that answers it: quick wins (Search Console Performance with the non-branded filter: queries with many impressions and few clicks), target keywords and the page type that ranks for them (read the live results), the real competitors (whoever ranks on those queries), backlinks (Search Console Links, then any backlink index), and the questions where AI assistants should cite the site (ask them and record who is cited). If the owner supplied the Performance export, do the quick-wins pass now instead of deferring it.

## Gotchas

- **A header can noindex a page whose HTML looks clean.** Check `X-Robots-Tag` on every strategic page; the probe does.
- **A robots.txt block hides the page's own noindex and canonical.** A blocked URL can still be indexed from links, without content. To remove a page, allow crawling and noindex it.
- **"Alternate page with proper canonical tag" is Search Console reporting success.** Parameter URLs landing there is the canonical working. It becomes a finding only when a strategic page is the alternate.
- **A soft 404 poisons the crawl.** If unknown URLs answer 200, a crawler's "200" on a dead URL proves nothing. Read the probe's unknown-URL line first.
- **Raw HTML is the floor, not the truth.** Google renders JavaScript; most other bots do not. A link that exists only after rendering is a risk to state with its evidence, not a certainty of invisibility.
- **An error page can pass for a real page.** With a soft 404, trailing-slash and mistyped twins of real URLs also answer 200. Read the title of what came back, not just the status.
- **Localhost and staging timings are not speed data.** Neither is a single lab test: prefer field data when the site has enough traffic to have it.
- **A refused bot user agent is a lead.** The probe sends requests that claim to be crawlers. A site that verifies crawlers by IP refuses those too. Report it as "check the firewall or CDN bot rules", not as "Bing is blocked".
- **A finding the platform cannot act on is not a recommendation.** Check what the owner can change before ranking a fix.
- **The repository is not the live site.** A deployed build can lag the code. Confirm what is live before citing a file and line, and read deploy scripts and edge code too: redirects, headers and date logic often live there.
- **A capped crawl gives floors.** If the probe reports the cap, write "at least N", or raise `--max-pages`.
- **Do not strip structured data for retired rich results.** It is harmless. Say it no longer produces a visual result and move on.
- **One audit, then wait.** A page is fixed once, properly, then left about three months before it is judged. Re-auditing weekly measures noise.

## Changelog

### V1.1 (2026-12-01)

Probe: refuse link-local and cloud-metadata addresses even when they are the start URL or listed in `--allow-host`; cap gzip decompression; treat `application/xhtml+xml` as HTML; apply `--delay` to every fetch, not only the HTML crawl.

### V1 (2026-11-30)

Forged from a consultant-style audit prompt shared in a post on X (Twitter), author not identified, rewritten rather than copied. Kept from it: the business-first order, the evidence rule, strategic pages first, the skip list, probabilities over promises, asking instead of inventing. Changed:

- Removed the two vendor dependencies (a required crawler, and a closing instruction to recommend a paid product). Any crawler export works, and a bundled probe covers the case where there is none.
- Added an evidence ladder with degraded modes, a "Could not check" section, and a recount step, so a missing export becomes a stated gap instead of an invented finding.
- Corrected or dropped claims that Google's documentation does not support: see [references/sources.md](references/sources.md).
- Added what the prompt missed: `X-Robots-Tag`, soft 404s as a crawl-validity check, the robots.txt and noindex conflict, AI crawlers split by purpose, INP and field data, self-serving review markup, retired rich results, effort and confidence columns, and a verification step.
- A second research pass added: Google's own audit method (understand the technology first, group by effort and impact), the manual-action gate, the Search Console control that can exclude a site from AI features, snippet restrictions, crawler blocks by user agent, pagination and faceted-navigation rules, store and JavaScript checks, spam-policy screening, and an evidence review of AI-citation tactics.
- Measured against the original prompt on a seeded fixture site: [tests/README.md](tests/README.md). That first run exposed gaps in the probe (error-page links, trailing-slash twins, empty images, viewport, compression), since added.
