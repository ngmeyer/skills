# write-well — Eval harness

**Level:** Prompt-only. Output is prose and non-deterministic, so there are two layers: a structural eval that runs in seconds and gates every push, and a voice-fidelity protocol that needs real writing samples and a judge model and is run by hand.

## Layer 1: structural eval (`eval.sh`)

Asserts the design contract of `SKILL.md` and its references:

- Frontmatter (`name`, `description`, `argument-hint` advertising `--voice`)
- The five-part core (Voice, VAKS, Rhythm, Specific over abstract, Story-first)
- Voices and personas: the three controls, the 6-axis fingerprint, both failure-mode guards, the register and author libraries
- The craft canon rules, the rules-as-defaults meta-rule, and the refusal to import grammar superstitions
- Register-first rules and the punchy closer named as a tell
- Ogilvy and Strunk & White incorporation points
- **1.3:** span-by-span editing, the skeleton pass, fact preservation, strength tiers, patterns #30 to #37 and their credits, the readers-not-detectors gotcha, the rewritten emotion rule, one em-dash budget, and `scripts/scan.py` run against a sloppy and a clean fixture (it must flag one and stay quiet on the other, skip code, and use only the standard library)
- **1.2:** the changelog lives in `CHANGELOG.md`, the hollow vs earned contrast test, the specificity ladder and rule priority, the analogy gate and stock metaphors, `references/openers.md`, and the but/therefore beat test
- **1.1:** the substance gate (brief, never invent, `[NEED:` marker), tic-safe cloning (structural hard constraint, tics never required), the edit feedback loop, the voice-fidelity reference, and the model-drift gotcha
- **Self-containment:** no personal-project names in the skill, references, scripts or fixtures, checked against a private term list (`WW_PRIVATE_TERMS` or `tests/private-terms.local`, never committed); without one the check prints SKIP
- **Dogfood:** em-dash density of `SKILL.md` and the purged reference files stays under budget
- Conventions: Gotchas, Changelog, 500-line cap

```bash
bash tests/eval.sh
```

Exit 0 means the contract is intact. Exit 1 means a regression.

## Before and after 1.3 (2026-12-11, one input, two runs per version)

Fresh agents edited the same AI-flavored company-blog draft (168 words, ten hard facts, one unsourced claim) with 1.2 or 1.3; a separate agent graded the four outputs blind.

| Version | Scores (of 10) | Facts dropped | Unmarked new claims in the post |
|---|---|---|---|
| 1.2 | 5, 7 | 1 (the company name) | 2 (a computed fleet total; "every day" from an average) |
| 1.3 | 7, 6 | 0 | 1 ("every working day" from an average) |

A small edge for 1.3 on two runs each: a hint, not proof. The useful result was what every version got wrong. All four opened a paragraph with a staged setup line ("It wasn't free."); three hardened or derived numbers; one kept the unsourced praise in the post behind a flag. Edit mode's lose-nothing step now says add nothing too, catalog #34 names the setup line, and `scan.py` flags it. The scanner also skips text inside double quotes, because every run's change notes quoted the phrases they removed and set it off. Inputs, outputs and the grading are not checked in.

## A real published post (2026-12-11)

The author's own 1,780-word newsletter essay, already edited by hand and published, went through edit mode once. The test was whether 1.3 leaves a human voice alone.
- **The scanner, as first shipped,** reported almost nothing: zero dashes, varied sentences, no stock phrases. That missed a habit the post repeats, the cross-sentence contrast ("X isn't A. It's B."). The scanner now counts that form, and it finds four in the original.
- **The edit** made 12 span-level changes (1,780 to 1,716 words). Every quotation and every number survived word for word, which was checked by diff, not taken from the edit's own report.
- **What it cut:** restated lessons (#30), staged lines (#34), one hollow contrast (#9) and one line about the document (#33).
- **What it kept:** the earned contrasts and a joke, and it explained why.
- **What it flagged:** an unattributed quotation in the published post, now marked `[NEED]`. It added nothing else.

## Layer 2: voice-fidelity eval (manual)

Tests whether `--like` output resembles a real author more than the alternatives do. Full protocol: [../references/voice-fidelity.md](../references/voice-fidelity.md). In short:

1. Hold out five or more of the author's published pieces that are not among the samples.
2. Extract a style-free brief from each (substance only).
3. Draft each brief with no skill, with write-well's default voice, and with `--like <voice file>`.
4. A judge model sees the real piece and two drafts, picks the closer one, and notes how each differs.
5. Run every comparison twice with the order swapped; count only agreeing verdicts.

A change may be described as improving voice only if it wins on held-out pieces against both the previous version and the no-skill baseline. Rerun after a model change.

**Status:** the protocol is documented and has not yet been run against write-well. No fixtures are checked in, because real writing samples are private; keep them outside the repo.

## What this does NOT test

- Whether a given draft is good. Layer 2 measures resemblance to past writing, not quality.
- The default (no `--like`) voice. That still needs a human reader.
- Whether the model obeys the substance gate at runtime (asks or marks `[NEED: …]` instead of inventing).
- Whether corrections are extracted correctly from an author's edits.

## Extending

- When a real run invents content, caricatures a voice, or misses a tell, add a structural assertion for the rule that should have prevented it and a Gotcha in `SKILL.md`.
- When Layer 2 is run, record the win rates and judge consistency in the `SKILL.md` changelog, without the sample text.
