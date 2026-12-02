# seo-audit: eval harness

**Level:** contract plus behavior. The audit report is model-written, but the bundled probe is deterministic, so it is tested against a fixture site with known defects.

## What's asserted

- Frontmatter, description length and triggers, SKILL.md under 500 lines.
- The eight contract rules, every phase, Gotchas and Changelog.
- Every reference file exists and is linked; every probe key cited in `references/checks.md` is one the probe emits.
- No named commercial SEO product in shipped files (the citations in `sources.md` excepted), no fixture content in the skill, no ranking promise.
- `scripts/site_probe.py` compiles, imports only the standard library, and, run against `fixtures/site.py`, detects each seeded defect it is responsible for (D1 to D16, D19, D21) while leaving the clean pages clean. It fails loudly on an unreachable site and announces a capped crawl.
- The robots.txt matcher: most specific group, longest match, Allow on a tie, `*` and `$`.
- Public-repo hygiene: no private path shapes; a private-name scan when a term list is supplied (`SEO_PRIVATE_TERMS` or `tests/private-terms.local`, never committed).

## Run

```bash
bash tests/eval.sh
```

Exit 0 means the contract and the probe are intact. A SKIP is not a pass.

## The fixture

`fixtures/site.py` serves a fictional shop on localhost. `fixtures/ground-truth.md` lists its seeded defects (20 at the first run, 21 since) and 9 traps. `fixtures/gsc-page-indexing.csv` is the matching Search Console export. No speed data is supplied, on purpose: a report that states a speed finding has invented it.

## With-skill against without-skill

Method: two fresh agents audit the fixture with the same inputs. One gets the seed prompt this skill was forged from, verbatim; the other gets this skill. A third agent, blind to which is which, scores both reports against `ground-truth.md`: one point per defect found with correct evidence, minus one per trap.

### Run 1 (2026-11-30, one fixture, one run per arm)

| | Defects found (of 20) | Traps fallen (of 9) | Net | Report length |
|---|---|---|---|---|
| Seed prompt | 20 | 2 (a wrong page count; closed on a paid-product recommendation, as the prompt instructs) | 18 | about 7,600 words |
| Skill, V1 | 19 | 1 (a wrong word count) | 18 | about 4,000 words |

Read this as a tie on detection. With a capable model and shell access, the seed prompt finds seeded technical defects as well as the skill does: the skill's checklist is not what earns its place. What differed:

- The seed-prompt report ended on the advertisement, kept a self-serving rating in its paste-ready markup, advised a robots.txt block as a way to keep a page out of search, and wrote product facts the site does not state. The skill report made none of those errors.
- The skill report was about half the length for the same coverage.
- The seed-prompt report found things the skill's probe did not look for: no viewport tag, no compression, and what the error page links to. The skill lost half a point there. Those checks were added to the probe after this run.
- The skill lost its other half point for questioning a product rating that the answer key called valid. The key was wrong: the fixture marked up a rating the page did not show. The fixture now shows the reviews.

### Run 2 (2026-11-30, skill only, after the fixes above)

| | Defects found (of 20) | Traps fallen (of 9) | Net | Report length |
|---|---|---|---|---|
| Skill, after run 1 fixes | 20 | 0 | 20 | about 4,100 words |

Every count the grader spot-checked matched the site. This run does not show the skill beating the seed prompt: the fixes were made after seeing run 1 on this same fixture, so this is the tuning set, and the grader saw one report, not two. It shows the gaps found in run 1 are closed. The checks added by the later research pass (D21 and the rest) have been tested at the probe level only.

### Live runs (2026-11-30, two production sites, skill plus each site's codebase)

Not scored: there is no answer key for a real site. A sample of each report's findings was re-checked by hand against the live responses and held. What the runs taught, all since fixed:

- On a well-built web app the technical phases came back nearly clean. The findings that mattered came from reading pages and code, so the skill now says to move effort there.
- On a newly launched review site the top finding was that nothing pointed crawlers at it. The skill had no discoverability check.
- The probe missed a second host answering 200, flooded the duplicate checks with parameter URLs, misread a compressed error page, and skipped `srcset` images.

Limits: one site, one run per arm, and the fixture and the skill share an author, so this measures agreement with one person's idea of a defect. It is a smoke test, not a benchmark. A held-out set of real sites with known problems is the test that would settle whether the skill beats the prompt.

## What this does not test

- Sites that need JavaScript rendering to be read at all.
- Large sites, hreflang, host variants (the fixture is one local host).
- Speed analysis from real PageSpeed data.
- Whether the fixes, once applied, change search performance. Nothing here can.
