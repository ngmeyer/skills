# Visibility in AI answers

Owners ask whether AI assistants can cite them. Most advice sold on this is unproven. This file separates what the platforms document, what independent studies measured, and what to leave alone. Sources and dates are in [sources.md](sources.md).

## What the platforms document

**Google (AI Overviews, AI Mode).** No extra requirements exist. A page is eligible when it is indexed and can be shown with a snippet. Google's guide says its AI features run on the same ranking systems as Search, and lists what to ignore: llms.txt and other special files or markup, "chunking" content, rewriting for AI, seeking inauthentic mentions, and over-investing in structured data. So the audit's Phases 2 to 7 are the AI audit for Google. Three things can still remove a site:

| Control | Where | Effect |
|---|---|---|
| Search generative AI control | Search Console, Settings | "Exclude" removes the site's links and content from AI Overviews and AI Mode. Default is include. Ask the owner what it is set to: a crawl cannot see it |
| `nosnippet`, `max-snippet:0`, `data-nosnippet` | Page HTML or `X-Robots-Tag` | Stops the content being used as input for AI Overviews and AI Mode. Probe key: `snippet_restricted_pages` |
| A CDN or firewall refusing crawlers | Hosting | Google names this beside robots.txt as a thing to check. Probe key: `bot_user_agents_treated_differently` |

`Google-Extended` is different: it limits model training and grounding outside Search, and does not affect Search or its AI features.

**Other assistants.** Each has a search crawler (it decides whether the site can appear in answers), a training crawler (a policy choice), and a user-fetch agent (it reads a page when a person asks about it, and may not obey robots.txt). Blocking the search crawler is the only one of the three that removes the site from answers. Tokens are in [sources.md](sources.md).

## What independent studies measured

Observational, mostly from 2026, several by companies that sell related tools. Treat them as direction, not law.

- **Being retrieved is what matters.** In a replay of 651 questions, every page ChatGPT cited was one its own searches had returned, and it cited about 44% of the pages it ranked first against about 4% at ranks 11 to 20. Retrieval explained far more of the variation in citations than any on-page feature.
- **The assistants do not copy the public top ten.** The same study found almost none of the cited pages in Google's or Bing's top ten for the question, though about half the cited sites appeared in Google's top fifty. A separate study of four million AI Overview citations found 38% in the top ten for the query and 31% outside the top hundred. Ranking helps; it is not a gate.
- **Popular tactics showed no benefit.** At equal retrieval rank, author boxes, FAQ blocks and schema.org markup went with slightly lower odds of citation, not higher. A study of 96,418 cited URLs found no advantage for sites with llms.txt, and a log study of 137,210 sites found 97% of llms.txt files were never fetched.
- **Raw HTML matters for the assistants that fetch live.** ChatGPT and Claude fetch pages during a conversation; such fetchers generally do not run JavaScript. This is the practical reason the raw-HTML checks in Phase 2 carry weight beyond Google.
- **Freshness has some support.** Cited pages skew toward recently updated ones, and a lab study found a visible recent date moved model choice. No study shows that re-dating a page without changing it earns citations. Recommend real updates with real dates, nothing else.

## What to report

1. Whether anything blocks the site from AI answers: robots.txt by bot purpose, user-agent blocks, snippet restrictions, the Search Console control (as a question).
2. Whether strategic content and links exist in raw HTML.
3. Whether the pages offer what Google's guide calls non-commodity content: first-hand experience, the site's own data, a point of view. This overlaps Phase 7; report it once.
4. How to measure: the Generative AI performance report in Search Console (impressions by page), and asking each assistant the buyer's questions ("best", "review", "price", "alternative to") and recording who is cited. Repeat the same questions later; answers vary run to run, so one check proves little.

Do not recommend: an llms.txt, AI-specific rewrites or chunking, FAQ markup "for AI", paid mentions, or a separate page for every phrasing of a question. Google classes the last as scaled content abuse.
