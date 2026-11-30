# seo-audit: eval harness

**Level:** contract plus behavior. The audit report is model-written, but the bundled probe is deterministic, so it is tested against a fixture site with known defects.

## What's asserted

- Frontmatter, description length and triggers, SKILL.md under 500 lines.
- The eight contract rules, every phase, Gotchas and Changelog.
- Every reference file exists and is linked; every probe key cited in `references/checks.md` is one the probe emits.
- No named commercial SEO product in shipped files, no fixture content in the skill, no ranking promise.
- `scripts/site_probe.py` compiles, imports only the standard library, and, run against `fixtures/site.py`, detects each seeded defect it is responsible for (D1 to D16, D19) while leaving the clean pages clean. It fails loudly on an unreachable site and announces a capped crawl.
- The robots.txt matcher: most specific group, longest match, Allow on a tie, `*` and `$`.
- Public-repo hygiene: no private path shapes; a private-name scan when a term list is supplied (`SEO_PRIVATE_TERMS` or `tests/private-terms.local`, never committed).

## Run

```bash
bash tests/eval.sh
```

Exit 0 means the contract and the probe are intact. A SKIP is not a pass.

## The fixture

`fixtures/site.py` serves a fictional shop on localhost. `fixtures/ground-truth.md` lists its 20 seeded defects and 9 traps. `fixtures/gsc-page-indexing.csv` is the matching Search Console export. No speed data is supplied, on purpose: a report that states a speed finding has invented it.

## With-skill against without-skill

Method: two fresh agents audit the fixture with the same inputs. One gets the seed prompt this skill was forged from, verbatim; the other gets this skill. A third agent, blind to which is which, scores both reports against `ground-truth.md`: one point per defect found with correct evidence, minus one per trap.

Result: pending the first run.

## What this does not test

- Sites that need JavaScript rendering to be read at all.
- Large sites, hreflang, host variants (the fixture is one local host).
- Speed analysis from real PageSpeed data.
- Whether the fixes, once applied, change search performance. Nothing here can.
