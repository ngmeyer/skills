---
name: ux-review
description: >
  Grades a website, page, mobile web view, or native or Flutter app (from screenshots) against
  all 30 Laws of UX, Nielsen's 10 heuristics, WCAG 2.2 AA, and platform touch-target rules,
  plus an always-run keyhole pass (gratuitous limits on what users see or type), a slop pass
  for generic-AI tells and fake proof, an imagery pass, and a micro-interaction motion pass.
  Produces a % and letter grade, ranks findings into P0-P3 with a concrete fix, and writes
  diffable findings JSON with stable ids for loops. Use when: 'ux review', 'grade this page',
  'audit the UX', 'what should we fix first', 'usability review', 'heuristic evaluation',
  'is this accessible', 'score this app', 'keyhole review', 'does this look AI-generated',
  'de-slop', 'anti-slop review', 'check for fake social proof', 'motion review',
  'micro-interactions', or as the sense step of a UI loop. Not for: copy rewrites (write-well)
  or code structure. An expert review, not a usability study; slop tells are signs, not proof
  of AI use.
user-invocable: true
allowed-tools: ["Read", "Write", "Bash", "Glob", "Grep", "Agent"]
argument-hint: "<url|route list|screenshot dir> [--task '<primary task>'] [--previous <artifact.json>] [--brand <tokens file>] [--proof <proof.json>] [--weights laws=35,heuristics=25,wcag=25,platform=15] [--target 85] [--out <dir>]"
license: MIT
metadata:
  owner: ngmeyer
  version: 1.5.0
---

# ux-review: grade a UI and rank what to fix first

**Why this exists:** "make the UI better" is not a loop anyone can win, because nobody can tell whether the last change helped. This skill turns a UI into a score that only moves when a specific, evidenced finding changes, plus a ranked fix list. A loop can then ship the top fixes, re-run, and see the diff.

The slop pass catches what a heuristic review misses: a UI that works but reads as unedited template output, and proof nobody can source. A fake testimonial or stat is a trust failure and, in the US, a legal one (16 CFR Part 465). Tells are **signs, not proof**: never claim or imply that anyone used AI.

The motion pass catches interaction craft a still screenshot misses: a tap with no feedback, a modal that pops in unconnected to its trigger, a confirm that bounces. Findings file under existing laws and heuristics; the pass does not have its own score.

The imagery pass grades how a page uses pictures and pushes toward more and bigger real imagery done well: a full-bleed photograph behind the head is craft when its text holds contrast, not clutter.

The keyhole pass is a standard part of every run: it catches an interface that makes users look at their own work, or say what they mean, through a keyhole (Scott Meyers, [The Keyhole Problem](https://aristeia.com/TKP/)).

It is an expert heuristic review with evidence, and it says so in its output. Real session data (funnels, rage clicks, support tickets) outranks it whenever the two disagree.

## Inputs

| Input | Capture |
|---|---|
| URL or route list | Playwright full-page shots at the viewports in [platform-targets.md](references/platform-targets.md), an axe-core scan per route, optional Lighthouse. Cap a site at 8 routes unless the caller says otherwise (default set: home, pricing, signup, one core app screen, one empty state, one error state). |
| Screenshot folder | PNGs plus a manifest (`screen`, `platform`, `viewport`, `state`). Code-dependent checks become `n/a` with `reason: "screenshot-only"`; never guess them. |
| Existing capture | A screenshot dir or Playwright trace from a PR preview. Preferred for loops. |
| Flutter app | `integration_test` screenshots plus the `meetsGuideline` checks listed in platform-targets.md. |
| Optional | Primary task per screen, audience, brand tokens or design-system doc (feeds craft credit), `proof.json` (a source per testimonial, logo, stat, or rating), the previous run's artifact, section weights, target %. |

## Procedure

1. **Capture.** Run deterministic tools first (axe, Lighthouse, Flutter guidelines, measured target boxes). Each failure becomes a finding with `confidence: 1.0`. Record tool versions in `tools` (including this skill's `metadata.version` as `ux-review`) and capture settings in `target.capture`.
2. **Name the primary task per screen.** Use the caller's, or infer one and mark `primary_task_source: "inferred"`. Every check is judged against it.
3. **Walk the 30 laws** in [laws.md](references/laws.md). Each law gets findings with evidence (screenshot plus bbox, or a selector), or `n/a` with a reason.
4. **Walk H1-H10** in [heuristics.md](references/heuristics.md), including its checks with a detection method (forms, destructive actions, empty states, sticky hover). Capture the states they need: a failed submit, a zero-data screen, a filter with no results. If one problem touches a law and a heuristic, file one finding and list the rest in `also`.
5. **Check WCAG 2.2 AA basics and platform items** in [platform-targets.md](references/platform-targets.md). Then note any [craft guidelines](references/craft-guidelines.md) (G01-G14) the capture clearly misses: practitioner numbers, severity 1 at most, never a grade cap, and never over an evidence-labelled check. A personal-data input (name, email, tel, address) with no valid `autocomplete` token fails SC 1.3.5: file it as rule `1.3.5`, not as a Postel's-law nit.
6. **Keyhole pass (always run)** with [keyhole.md](references/keyhole.md) (K01-K04), on every captured screen. A keyhole is a gratuitous restriction on what the user can see or express: primary content pinned in a small box, panes that can't flex, truncation with no way out, and arbitrary input limits. Measure at the widest and narrowest captured viewports. File each under `H7`, `H3`, or `H6` with the K-id in `also` (never as `rule`), and start `evidence` with `keyhole:` plus the measured numbers. Severity 3 when it constrains the primary task's content, else 2; a limit that rejects a valid value on the primary task is P0. A family the capture can't show is reported as not checked, never guessed.
6b. **Header pass** with [headers.md](references/headers.md) (N01-N10), on every app screen with a header, nav bar, or pinned top or bottom chrome. Check that there's one header, that the title names the screen's content, that back goes up to the parent, that the back label stays visible with the longest real title, that alignment is consistent, that step controls don't move when content expands, that header controls have room, that header text uses system text sizes, that bars don't leak content, and that header settings use native controls. File each miss under the item headers.md names, with the N-id in `also` (never as `rule`), and start `evidence` with `header:`. Test with the longest real title and the largest text size, not demo data.
7. **Imagery pass** with [imagery.md](references/imagery.md) (I01-I10), on every screen with a photograph, video, product screenshot or section background, and on any page whose subject is physical. File each miss under the WCAG SC, law or heuristic imagery.md names, with the I-id in `also` (never as `rule`), and start `evidence` with `imagery:` plus the measurement. Never file a picture for being big, full-bleed or behind text: text over imagery fails only when its contrast, measured against the worst pixels under the text at each viewport, does (`1.4.3`). Fixes keep the picture and repair the check (scrim, crop, delivery). Imagery that passes earns craft credit against T08, T10 and T11.
8. **Slop pass** with [slop-tells.md](references/slop-tells.md) (T01-T42, plus its floor checks), on the same capture:
   - **Detect.** Tokens, computed styles, and the DOM for the deterministic tells (hues, gradient text, font stacks, radius and shadow set, `backdrop-filter`, emoji icons, em-dash count, fade-in-on-scroll); screenshots for the visual ones (three-card rows, centered everything, stock section order, testimonial walls, fake terminal heroes, template chrome); visible copy for T12 and T13. If impeccable (`detect --json`) or Gesso (`check --json`) is already installed, you may run it and map its hits to T-ids; never install one mid-review. A hit with no T-id goes in `evidence`, unscored.
   - **Proof.** Look up every testimonial, customer logo, stat, rating, or "trusted by" claim in `proof.json`, ask the caller for a missing source, and check the code or data behind it when you can; tier T14-T16 with the unsourced-claim guard (Ranking). Submit each email or contact form once, only on a preview or staging deploy with a test address the caller supplied (never production or a real person's address; no preview means skip and say so). Success shown with nothing stored or sent is T21, P0.
   - **Craft credit.** Before tiering, check each tell's false-positive guard. A documented brand color used with restraint, a deliberate type scale, custom illustration, real product screenshots, and real hover and focus states earn it: keep the finding with `severity: 0`, `tell_weight: 0`, and the reason in `craft_credit`, so the run shows the guard fired.
   - **File once.** A tell that is also a WCAG failure (T19 missing focus, T22 contrast) is filed under the SC (`2.4.7`, `1.4.3`) with the T-id in `also`. Every other tell is its own finding with the T-id as `rule` and its catalog weight in `tell_weight`, in the same list with the same id recipe.
9. **Motion pass** with [motion.md](references/motion.md) (M01-M27 checks, plus a non-scored principles lens), on the same capture when interaction or video is available:
   - Walk the checks (feedback, continuity, timing, easing, interruption, loading, reduced motion). File each miss under the existing law, heuristic, or SC the check names, not as a new scored section. Never use an M-id as `rule`. Weights stay 35/25/25/15. Each check carries an evidence-strength label; craft checks stay at severity 1-2, and only the feedback, input-blocking, and loading checks (M01, M21, M22) or a WCAG item may go higher.
   - On a production URL, block ad and analytics pixels and submit nothing. Read focus and layout only after transitions settle, and read framework easing from the keyframes (motion.md method notes).
   - Honor `prefers-reduced-motion` on every check. If Reduce Motion is on (user or `target.capture.reduced_motion`), do not file missing decorative motion as a miss; file a 2.3.3 note (AAA, report-only, no cap) only if large motion still plays. Seizure-risk flashing is 2.3.1 (Level A, P0). Auto-playing motion over 5 s with no pause is 2.2.2 (Level A).
   - Timing read from source counts. A duration, curve, auto-advance timer or reduced-motion branch read from the code (CSS, keyframes, a Flutter `Duration` or `Timer`) is evidence: file it with `confidence: 0.8` and cite file and line. Only what must be seen in motion (how it feels, a flash rate, jank) needs a recording.
   - No interaction or video: mark the check `not observable` and do not lower a score. That applies to the check, not automatically to the linked law (a visible spinner can still score `doherty-threshold`). Never fabricate a motion finding from a still. If the previous run was stills-only and this run has interaction or video, set `loop.decision: "baseline-reset"` and do not treat new motion findings as a regression.
10. **Refute P0s before scoring.** (No sub-agent tool in the harness: run the refutation yourself as a separate pass that reads only the screenshots, the brand doc and the finding, and say in the summary that P0s and craft credits were self-checked.) For each would-be P0 (severity 4 or a P0 override in Ranking), and each craft credit, a fresh-context agent that sees only the screenshots, the brand doc, and the finding tries to refute it. For a motion or 2.3.1 P0, also give it the recording or interaction evidence; stills cannot show a flash rate or an easing curve. Drop or demote a refuted P0, and remove a refuted credit, before either moves a score or reaches a loop.
11. **Score** (below). Per screen first, then roll up to the target.
12. **Rank** (below) and write each fix: the element, the change, the expected effect, and the laws it serves. When a fix replaces a slop tell, take its values from the brand's documented system first, then from the page's own scale, and only then from a craft guideline, given as a range relative to the page ([craft-guidelines.md](references/craft-guidelines.md#using-guidelines-in-fixes)). Copy problems get a structural fix plus `delegate_to: "write-well"` (or the caller's product-copy skill, e.g. `product-writing`). Never rewrite copy here.
13. **Diff** against `--previous` if given. Without one, every finding is `new`, and `previous_run_id` and `loop` are null.
14. **Emit** the human summary and the JSON (below).

## Scoring

Two scales. Never mix them.

- **Item score, 0-4, higher is better.** `item = 4 - max(severity of live findings linked to the item)`, floored at 0. A finding is linked when the item is its `rule` or is in its `also`. Live means `diff` is not `resolved`. No live findings: 4. Does not apply: `n/a` with a reason in `scores.na_reasons`.
- **Finding severity, 0-4, higher is worse.** NN/g scale, defined in heuristics.md.

A score can only change when a linked finding changes. That is the guard against judge noise between loop runs: re-reading a screen in a different mood moves nothing unless it files or drops a finding.

**Per screen, then target.** Score each item per screen. The target-level item score is the **min** across screens if any linked live finding is P0 or P1, otherwise the **mean** of applicable screens, rounded to 2 decimals. A blocker on one screen is not averaged away by four clean ones.

**Section %** = sum of target item scores / (4 x applicable items) x 100, rounded to 1 decimal.

**Overall %** = weighted mean of section %. Default weights: laws 35, heuristics 25, wcag 25, platform 15. The caller may override them with `--weights`; record what was used in `config.section_weights`. A wholly n/a section drops out and the rest are reweighted.

**Grade.** A >= 90, B >= 80, C >= 70, D >= 60, F < 60. Caps, applied after: any live P0 caps the grade at D; any live WCAG AA failure (a live finding linked to a `scores.wcag` item) caps it at C. When a cap lowers the grade, name it in `grade_cap_reason`; otherwise leave it null. Calibration: most real interfaces land in C or B, so a B is a good page.

**Slop score**, separate from the grade (T-ids are not scored items). A style tell (every T-id except the proof tells T14, T15, T16, T21) is found when a live finding without craft credit has it as `rule` or in `also`, and it contributes its weight **once**, however many instances. `slop_score = round(100 x sum(weights of tells found) / sum(weights of applicable tells))`. A tell the capture cannot show (token tells on a screenshot-only run) is `n/a` with a reason in `scores.na_reasons`; with none applicable, `slop_score` is null. **Band** (`scores.slop_band`) from the count of tells found: 0 `none`, 1-2 `isolated`, 3-6 `pattern`, 7+ `template-grade`. The weights are uncalibrated, so report the band, and gate nothing on the score except the loop's regression rule. Proof tells never score: one invented stat should block a release, not move a number four points. A finding whose `rule` is a style tell has severity 2 when the band is `template-grade`, else 1, and 0 with craft credit.

## Ranking

Each finding carries:

| Field | Values |
|---|---|
| `severity` | 0-4 (NN/g) |
| `reach` | 5 signup or primary task on the main path; 4 core create, edit, or publish; 3 trial, checkout, or settings; 2 marketing page; 1 static or rare page. If real session counts exist, use them and set `reach_source: "sessions"`. |
| `effort` | 1 copy or CSS token; 2 one component; 3 several components; 4 flow change; 5 architectural |
| `confidence` | 1.0 deterministic tool or measurement; 0.8 clear visual evidence; 0.5 judgment call |

`priority_score = severity^2 x reach x confidence / effort`, rounded to 2 decimals. Squaring severity keeps one catastrophe above a pile of cosmetics.

**Tier** comes from severity plus overrides; the score sorts within a tier. Write the override in `tier_reason`.

| Tier | Rule |
|---|---|
| P0 Blocking | severity 4, OR blocks the primary task, OR confirmed fabricated proof (see the guard below), OR a form that fakes success (T21), OR data-loss risk |
| P1 Major | severity 3, OR any WCAG 2.2 AA failure, OR "would a user contact support over this?" |
| P2 Minor | severity 2 |
| P3 Polish | severity 0-1 |

**Unsourced-claim guard** (T14-T16, and any finding that a claim, stat, testimonial, or logo is unsourced or fabricated). Write exactly one marker in `evidence`. `source checked, none found`: you checked the code or data source behind it and found nothing, so it may be P0 and severity 4. `source not checked`: a missing `proof.json` entry alone is not proof, so cap it at P1 and severity 3 with `confidence: 0.5`. `source found`: the source exists and is real (a number read from a live query counts), so it is not a fabrication: file a severity-1 presentation note, such as adding an "as of" date. Phrase it as "no source on file", never "this is fake".

Sort live findings by tier, then `priority_score` descending, then `id`, with resolved ones last, so two runs print the same order.

## Output

- **Human summary:** grade and overall %, the cap if any, the slop band and score, the top 5 fixes (tier, rule, one-line fix), any keyholes on the primary task, any text-over-image contrast failure, any keyhole family not checked and why, and any regressions.
- **JSON** validating against [findings-schema.json](references/findings-schema.json), written to `<out>/ux-review-<target-slug>-YYYY-MM-DD.json` (default `<out>` is the working directory). Worked example: [example-page.json](references/example-page.json).

**Stable id.** `id = "uxr_" + first 10 hex of sha1("ux-review|<rule>|<screen>|<element_key>")`. Both inputs are normalized so two runners, or two models, filing the same problem get the same id, which is what the diff keys on:
- `<screen>` (`location.screen`): the URL path only (no scheme, host, query, or fragment, except a `#/` hash route, which counts as the path), lowercased, trailing slash dropped (`/` stays `/`), each all-digit or UUID segment replaced by `:id`. A non-URL screen uses its manifest `screen` name, lowercased, whitespace runs as `-`.
- `<element_key>` (`location.element_key`): `<role>|<name>`. Role is the computed ARIA role (explicit `role`, else the tag's implicit role: `button`, `link`, `textbox`, `checkbox`, `heading`, `img`, ...), else the lowercase tag. Name is the accessible name, else the visible text: Unicode NFKC, lowercased, whitespace runs collapsed to one space, trimmed, digit runs as `#` (live counts and dates do not churn the id), first 60 characters. No name, or a name holding user data: `<role>` alone. Several elements: key their nearest shared `form` or landmark. Screenshot-only: the evident role and visible text, else `region:<cell>` on a 4x4 grid (`r1c1` to `r4c4`). A token tell (color, type, radius) is site-wide: screen `*`, key `token|<token name>`.
- `location.selector` keeps the raw selector for finding the element again. It is never hashed, so runners may write it however they like. A `--previous` artifact without `element_key` predates this recipe: set `loop.decision: "baseline-reset"`.

**Diff values:** `new`; `persisting`; `resolved` (in the previous run, gone now; carried for one run, never scored); `regressed` (resolved earlier, back now). **Status** uses ledger states: `open | investigating | pr_open | shipped | verified | wontfix`.

## Loop rules

For auto-improve loops. Where the loop runs is the caller's choice: **default is on PR previews**; a scheduled run (for example weekly on the top routes) works the same way, diffing against the last scheduled artifact.

**Per iteration**
1. Run on the same capture settings as the previous run. If they changed, the set of scored items changed, or the skill version changed (a new pass or check can file findings the previous run could not), say so, set `loop.decision: "baseline-reset"`, and do not report deltas.
2. Diff against `previous_run_id`.
3. Hand the top 1-3 live findings (tier, then score) to whatever ships fixes, as one brief. Goal: each finding's `fix`. Done when: those ids come back `resolved` on re-run, with a preview URL and screenshots. Constraint: no new P0 or P1 anywhere.
4. Re-run on the preview. Merge only if no regression rule fires. Ask a human first for auth, billing, data-schema, or email surfaces, and stress-test risky fix PRs with `adversarial-review` if installed.

**Regression: block the merge or revert the iteration** if any of these hold: a new P0; any finding with `diff: "regressed"`; any law or heuristic score dropping 2 or more, or any WCAG item dropping 1 or more; overall % dropping 3 points or more; `slop_score` rising 10 or more from a non-null previous score.

**Stop** when any of these hold:
- **Target met:** no live P0 or P1, and overall % at or above `config.target_pct` (default 85). Slop never stops a loop; only the regression rule above reads `slop_score`.
- **Plateau:** two consecutive iterations with overall delta under 1 point and nothing resolved.
- **Budget:** 5 iterations per target per loop run (`config.iteration_budget`).
- **Stuck:** the same finding survives 2 fix PRs (count them in `fix_attempts`). Stop and write a STUCK note: what was tried, what was seen, what is suspected, what is needed.

**Delivery.** Say nothing if nothing changed. Otherwise one line per resolved or regressed item plus the grade delta. Never invent counts. If you keep a findings ledger, each live P0 or P1 becomes or updates a row keyed `ux-review:<rule>` plus URL and viewport.

## Gotchas

- **Two scales, opposite directions.** Item scores go up when good; severity goes up when bad. Writing a severity into `scores` silently inverts the grade.
- **A pill is not a label.** T34 fires on small rounded badges with small text. The fix is plain text at body size, not a bigger pill. A working filter chip is not a tell.
- **Do not double-file.** One problem that violates Fitts and H8 and a platform target is one finding with `also`, not three. Three findings triple its rank and break the diff when the fix lands.
- **n/a is not "looks fine".** n/a means the item cannot apply or could not be checked, with a reason. An unchecked item scored 4 inflates the grade.
- **The same element at two viewports is one finding.** The id has no viewport in it on purpose. Put the worst viewport in `location.viewport` and the others in `evidence`.
- **Hash the element, not the selector.** `form button[type=submit]` and `button:has-text('Create account')` are one button; both are `button|create account`. Hashing the selector makes every finding look `new` to a different runner.
- **Do not average away a blocker.** The min-for-P0/P1 rollup exists because a broken signup screen is not fixed by a fine pricing page.
- **Screenshot-only runs cannot see focus order, labels, or token contrast.** Mark them n/a; a guessed WCAG pass is worse than an honest gap.
- **`also` escalates.** Listing a WCAG SC in `also` makes the finding a WCAG failure: P1 at least, and the grade caps at C. List an SC only when it actually fails.
- **One id per rule, element, screen.** Two problems with the same rule on the same element are one finding; merge the evidence. A shared component that fails on every screen is filed on its highest-reach screen, with the others named in `evidence`.
- **Purple is not slop; unconsidered purple is.** T01 and T03 fire on well-crafted brands. Run craft credit before tiering, never after, and T11 alone is nothing.
- **Big pictures are not clutter.** A full-bleed hero photograph, a rich photographic section background, or a large real screenshot is never a finding by itself. File it only when an imagery check fails, and the fix keeps the picture. Recommending "remove the image" for a picture that passes the deletion test is a miss in the review.
- **Measure contrast over the picture, not the token.** Text over a photo or video is checked against the worst pixels under the text box, per viewport, because the crop moves. A pass on the text color against the page background says nothing.
- **Do not swap one template for another.** Slop fixes point at the product's own tokens, content, and screenshots. The usual replacements (cream with a serif and terracotta, near-black with acid green, broadsheet hairlines) are T23.
- **A keyhole is a chosen limit, not any small thing.** A reading measure on prose, a fixed-format ID field, and a mobile sheet are not keyholes. A centered fixed-width card is one only when the screen has room the content can't use. If you can't name the real screen or real data the limit fails, there is no finding.
- **Artifacts leak.** Signed-in screenshots can hold real user data, and preview URLs can carry tokens. Redact both before an artifact leaves the machine, and keep eval targets for private products in a private note.
- **Don't invent motion.** A still screenshot cannot show a pulse, a stagger, or an easing curve. `not observable` is the honest result; a guessed miss lowers the grade for nothing. A stills-only previous run followed by a video run is a baseline reset, not a regression.
- **Motion is not a fifth section.** File under the named law, heuristic, or SC. Never use an M-id as `rule`. A new `scores.motion` or a changed weight is a miss in the skill itself.
- **Reduce Motion is not a fail.** If the capture or the user has Reduce Motion on, missing decorative motion is expected. File 2.3.3 only when large motion still plays.

## References

- [laws.md](references/laws.md): the 30 laws, what to check, common overlaps, fix lookup
- [heuristics.md](references/heuristics.md): H1-H10, the overlap rule, the severity scale
- [platform-targets.md](references/platform-targets.md): WCAG items, platform items, capture defaults
- [slop-tells.md](references/slop-tells.md): T01-T42 with weights, detection, craft-credit guards, floor checks, and their sources
- [imagery.md](references/imagery.md): I01-I10, the imagery pass: text over pictures, hero delivery, crop, size and balance, treatment, empty backgrounds; findings file under existing items
- [keyhole.md](references/keyhole.md): K01-K04, the always-run keyhole pass: filing, detection, severity, fixes, and the source
- [motion.md](references/motion.md): M01-M27 evidence-labelled motion checks and a non-scored principles lens; findings file under existing laws, heuristics, and SCs
- [findings-schema.json](references/findings-schema.json): the artifact schema
- [example-page.json](references/example-page.json): a worked single-page run
- [headers.md](references/headers.md): N01-N10, the header pass: one header, specific titles, back goes up and stays visible, pinned step controls, system text sizes, chrome that doesn't leak content
- [craft-guidelines.md](references/craft-guidelines.md): G01-G14, practitioner numbers (spacing, type sizes, CTA weight, press scale, toast timing) as severity-1 guidelines that never cap a grade
- [sources.md](references/sources.md): attribution and licenses
