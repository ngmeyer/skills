# write-well changelog

Version history for [SKILL.md](SKILL.md), newest first. Kept out of SKILL.md because SKILL.md loads in full every time the skill runs, and none of this changes how a piece gets written.

### 1.2 (2026-11-29): borrowed from a composed skill pack
Compared write-well against [content-skills](https://github.com/artemnovitckii/content-skills) by Artem Novitckii (MIT): five single-purpose skills (dumbify, storytelling, viral-hooks, anti-ai-writing, voice-dna). Kept write-well as one skill, because the pack needs hand-written clauses to stop its own skills from contradicting each other, and write-well's on-demand references already keep the always-loaded part small. Took five ideas, rewritten in this skill's own words and register rules:
- **Changelog moved here.** It was about a third of SKILL.md, loaded on every run, and none of it changes how a piece gets written. SKILL.md keeps a `## Changelog` pointer.
- **Hollow vs earned contrast** (edit catalog #9). The flat ban on "not X, it's Y" now has a two-part test: keep the contrast when B is concrete and the piece delivers it; cut it when B is vague significance. Cross-sentence and rhetorical-question forms are named.
- **Specificity ladder and rule priority** (core #4, craft canon). Four rungs (vague, specific, concrete, lived), aim for concrete; when rules collide, rank accurate, clear, specific, voiced, stylish.
- **Analogy gate** (craft canon #18a, banned words). Five tests an analogy must pass in exposition, a default frequency, and a list of stock metaphor families and verbs for abstract work. Fiction and figure-heavy author voices are exempt.
- **Openers reference** ([references/openers.md](references/openers.md)) and **but/therefore** (core #5). The four ways an opener fails, the deadline each platform sets, and variants that differ in approach. Between story beats, the connector reads as *but* or *therefore*, never *and then*.
- Left out on purpose: "go viral" framing, pain agitation, a fixed reading-grade target (plain-language moves already live in the canon), and voice-dna's verbatim tic list (the caricature path 1.1 removed). The pack's files also run 20 to 29 em-dashes per 1,000 words while one of them bans the em-dash, the same contradiction 1.0 fixed here, so rules were taken, never prose.

### 1.1 (2026-11-17) — substance gate, tic-safe cloning, edit feedback loop
Prompted by Michael Taylor's write-up of a voice-cloning experiment ("How I Finally Got AI to Write Like Me," Every, 2026). His measured findings (one writer, small held-out sets, so treat as a strong hint and not a law) cut against three things 1.0 did:
- **Substance first.** New section and checklist item. 1.0 told the model to "inject opinions" and hit a sensory-detail quota per section, which in nonfiction for a real author is an instruction to fabricate. Opinions, anecdotes, and detail now come from a brief; thin briefs get a question or a `[NEED: …]` marker.
- **Tic-safe `--like`.** 1.0 harvested "recurring phrases or verbal tics" from a sample and allowed a catchphrase to become the hard constraint. That is the greatest-hits path to caricature. Tics are now permitted at the sample's rate and never required; the hard constraint must be structural. Added sample-selection guidance (same format, recent, transcripts as fallback).
- **Edit feedback loop.** The author's edits become dated corrections in a user-owned voice file that outranks the described fingerprint.
- **Fidelity eval, documented.** `tests/README.md` and [references/voice-fidelity.md](references/voice-fidelity.md) define the test the old "blind voice A/B" note only gestured at: style-free brief, drafts with and without the skill, pairwise judge against the real piece, order swapped. **Not yet run on write-well**; no outcome delta is claimed for 1.1.
- Two gotchas: a described voice is a guess until tested, and the rules are model-specific.
- Deliberately left out: the optimizer loop itself (GEPA and similar). It builds a per-author skill, which is a different product from a general craft skill.

### 1.0 (2026-06-10) — first release
First real version of write-well. **Lightly tested in real prose so far** (a few passes), so expect iteration; the dated entries below are the pre-release development log, not a maturity claim. 1.0 ships the five-part core, the voices & personas system (6-axis fingerprint, register + author libraries, the two failure-mode guards), the deduped craft canon (Strunk, Zinsser, Orwell, Williams, Lanham, Clark, Pinker, Le Guin, McPhee, Provost, plus Ogilvy and Strunk & White 4th-ed), the 29-pattern AI-tell edit catalog, and a countable em-dash budget the skill dogfoods.

The fix that triggered cutting 1.0: write-well's *output* ran heavy on em-dashes. Two root causes, both addressed:
- **The rule was advisory and post-hoc.** "Near-zero" lived in the checklist and Gotchas, a cleanup pass the model was trusted to run after drafting. Replaced with a **countable generation-time budget** (aim zero, cap ~2 per 1,000 words nonfiction; don't type it, then *count* `—` in the final pass and replace each non-interruption). New "Punctuation budget" section, hardened checklist item, and a first final-pass prompt that counts.
- **The skill contradicted itself.** Its own SKILL.md ran ~30 em-dashes per 1,000 words, full spray, so the in-context exemplar taught the opposite of the rule. Rewrote SKILL.md to meet its own budget, and added a **dogfood eval** (`tests/eval.sh` counts em-dash density in the skill's files and fails if SKILL.md regresses). The voice-override exception (DFW and the like) is preserved.

**Development log (pre-1.0) — what was built, and when. The V-numbers are the build passes, not shipped releases.**

### V2.3 (2026-06-07) — Strunk & White studied in full (4th edition, the source of record)
Studied *The Elements of Style*, 4th ed. (the source provided), and drew the composition principles from it (copyrighted text consulted and paraphrased, not reproduced). Strunk was already credited five times (omit-needless-words, active voice, positive form, specific/concrete, emphatic-word-last); the dedup had hidden him. Three genuinely-new rules added, plus a resolved tension. **All numbering follows the 4th edition, matching six-pager** (an earlier draft used the 1918 numbers, corrected against the 4th-ed text):
- **Express coordinate ideas in similar form** (Rule 19). New canon rule; load-bearing in lists, goals, tenets, headings.
- **Keep related words together** (Rule 20). New; proximity shows relationship, so don't split subject from verb.
- **Make the paragraph the unit of composition** (Rule 13). New, *register-gated*: exposition/argument fronts the point; the core's story-first rule still governs narrative. Precision note: the 4th ed *dropped* the explicit "begin with a topic sentence" (that's Strunk's 1918 Rule 9, condensed into Rule 13), so it's prescribed by name, not cited as a 4th-ed rule.
- **Voice vs. White's "do not inject opinion."** Stated and resolved: White cuts *gratuitous* opinion in exposition; write-well's voice is earned, relevant stance. Register decides.
- Folded "avoid a succession of loose sentences" (Rule 18) into the vary-rhythm rule. Left the Elementary Rules of Usage (Rules 1–11: comma/colon/dash/agreement/case) out, since those are correctness, not craft.
- **Then studied White's Chapter V ("An Approach to Style").** Finding: it adds no new positive rule; it supplies the *restraint half* of voice. Added a **voice-discipline note** (place yourself in the background, don't overwrite or overstate, no breezy manner, prefer standard to offbeat, don't explain too much) tied to the existing caricature failure mode, and sharpened draft mode's dialogue rule (no adverb-propped "said"). White independently corroborates the AI-tell catalog from the stylist's side.

### V2.2 (2026-06-07) — Ogilvy's "How To Write" memo, incorporated three ways
From Ogilvy's 1982 staff memo (the 10 rules plus the Roman & Raphaelson lineage it points to). Sorted by *what kind of rule each is*, not bolted on whole, since the memo is mostly a business-register playbook, not new core rules:
- **Core canon.** Ogilvy added as a cited authority (short words, no jargon already lived in the canon; he corroborates, doesn't duplicate).
- **Edit-process.** A new *cooling-off pass* in the craft canon: sleep on it, then reread aloud and edit, get a colleague to improve it, check your quotations and facts. Surfaced as edit-mode step 5.
- **Register layer.** Rules 2/5/9/10 folded into the business registers (`plain-professional`, `executive-brief`, `punchy-marketing`): write the way you talk, ≤2 pages, **make the desired action unmistakable**, and don't-write-when-you-should-talk as the register's boundary.
- **Author voice.** Added `ogilvy` to the voices library (the ad-man's prose: concrete, benefit-led, zero jargon), distinct from applying his rules.

### V2.1 (2026-06-04) — register-first + register voices (real-use feedback)
From using V2 on performance feedback, where the punchy default fought the task. Four fixes:
- **Register & tone, set first.** The punch bias (short kicks, the dramatic closer, "don't narrate the landing") is now explicitly a *register tool* for marketing/fiction/essay, **not the default**. Measured registers (feedback, professional, diplomatic, reference, academic) get even rhythm, balance, and substance-led endings.
- **Named the punchy short-fragment closer as its own AI tell.** Don't reach for it by reflex; close on substance in measured prose.
- **Em-dashes → near-zero by default** (a top AI tell now), not the old ~4/1,000 budget; triples tightened. Budget rises only if a `--like` sample uses them.
- **Register voices** (`plain-professional`, `warm-feedback`, `diplomatic`, `executive-brief`, `conversational`, `academic`, `punchy-marketing`, `storyteller`), pickable by *what you're writing*, since the author-name voices are useless if you don't know the author. Author voices kept as a power-user library.

### V2 (2026-06-02) — voices & personas + the craft canon
Two research-backed expansions ([deep-research](deep-research) on the style canon plus on voice/persona/stylometry):
- **Voices & personas system.** `--voice` / `--persona` / `--like`, built on a 6-axis voice fingerprint (diction, syntax, rhythm-variance, POV, tone/punctuation, stance) with a starter library plus 2–4 exemplars each. Engineered against the two documented failure modes: regression-to-generic (arXiv 2509.14543, "LLMs default to a generic style… stripping the personal touch") and caricature/stereotype-amplification. The persona/voice split follows the rhetoric distinction (ethos/persona is the *implied author*, separate from style mechanics).
- **The craft canon.** A deduped positive ruleset across ten authorities, adding what the anti-AI references lacked: Williams' characters-as-subjects plus cohesion (old→new), Lanham's Paramedic Method, McPhee's structure law, Pinker's classic style plus curse-of-knowledge, and the **rules-as-defaults-not-commandments** principle (Pinker vs Strunk/Orwell: keep the positive maxims, demote the grammar superstitions). Deliberately did NOT add the no-passive/no-split-infinitive folklore.

### V1 (2026-05-27)
Merged `human-writing` (drafting craft) plus `humanizer` (29-pattern edit catalog) into one positively-framed skill: lead with *what good writing has* (voice, VAKS, rhythm, specificity, story-first) and treat AI tells as the absence of those, fixed in `edit` mode. Added Gary Provost's sentence-variety/read-aloud principle. Genericized domains (no project-specific names). Sources: VAKS plus story arc (Vinh Giant); edit catalog (Wikipedia "Signs of AI writing"); rhythm (Provost).
