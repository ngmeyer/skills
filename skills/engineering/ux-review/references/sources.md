# Sources and attribution

Rules here are our own words. Where an idea came from another project, it is credited below. No text is copied verbatim from any of these sources.

| Source | License | What this skill takes from it |
|---|---|---|
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) ([critique.md](https://github.com/pbakaus/impeccable/blob/main/skill/reference/critique.md), [audit.md](https://github.com/pbakaus/impeccable/blob/main/skill/reference/audit.md)) | Apache-2.0 | The scoring shape: 0-4 per heuristic with n/a renormalization, P0-P3 tiers, "would a user contact support?" as a P1 test, WCAG AA failures as at least P1, per-run snapshots for trends. Ideas paraphrased, no text copied. |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) ([ux-guidelines.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/28b3b8dee8c976df4fa3e94aed4e092ad43fcb03/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv), read at commit `28b3b8d`) | MIT, Copyright (c) 2024 Next Level Builder | Row numbers used as a lookup for fix wording in [laws.md](laws.md). Read from upstream only. |
| [Laws of UX](https://lawsofux.com/) by Jon Yablonski | site content, cited | The 30 law names and slugs. Check text is ours. |
| [NN/g: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) and [severity ratings](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/) | cited | H1-H10 names and the 0-4 severity scale. |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT, Copyright (c) 2026 Hallmark contributors | The fresh-context reviewer for P0s; the imagery pass and slop tells T24-T28 (paraphrased, see [imagery.md](imagery.md) and [slop-tells.md](slop-tells.md)). |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT | Fix the top three per round, with a small round budget. |
| [keysjoao/laws-of-ux-skills](https://github.com/keysjoao/laws-of-ux-skills) | MIT | Prior art for a Laws of UX checker. |
| [LemonFace0309/charles-skills](https://github.com/LemonFace0309/charles-skills) by Charles Liu (charles-design-principles, charles-design-laws, charles-design-tips, charles-polish, charles-ux-animation, charles-color-analysis, charles-app-audit) | MIT | In 1.3: the gaps behind WCAG 1.4.1, 1.4.4, 1.4.13 and 3.3.3, `ios-input-16`, the form, destructive-action, empty-state and sticky-hover checks in [heuristics.md](heuristics.md), detection methods for `von-restorff-effect` and `cognitive-bias`, M27 and the keyboard rule in M20. Paraphrased. charles-design-tips restates threads by Dan Liu and rules by Emil Kowalski; credit to them for the ideas that came through it. |
| [RICE prioritization (Intercom)](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) | cited | Effort as the divisor in `priority_score`. |
| W3C WCAG 2.2, Apple HIG, Material 3, Android, Flutter docs | cited | Thresholds in [platform-targets.md](platform-targets.md). |

The slop pass credits its own sources in [slop-tells.md](slop-tells.md#sources-and-attribution), and the keyhole pass in [keyhole.md](keyhole.md#sources).

The motion pass credits its own sources in [motion.md](motion.md#sources-and-attribution): HCI research (Heer & Robertson, Bederson & Boltman, Tversky et al., Dessart et al., Harrison et al.), NN/g, Apple HIG, Material 3, the MIT-licensed [meta/astryx](https://github.com/meta/astryx) design docs, and the WCAG 2.2 Understanding docs. Each check carries an evidence-strength label.

**Considered from charles-skills and not taken (1.3).** Each conflicts with evidence or a rule already here:
- "Answers within 400 ms (the Doherty threshold)": the IBM report behind the name sets no 400 ms limit ([laws.md](laws.md)).
- "Never use ease-in in product UI": an accelerating curve is right for permanent exits (M15, Material 3).
- "Always apply Disney's 12 principles": motion.md keeps them as a lens, not a check, for lack of evidence.
- A 3:1 focus ring graded under 2.4.13: that criterion is AAA, so it cannot cap an AA grade.
- APCA as the contrast floor: APCA is not normative; WCAG 2.2 ratios stay the floor.
- Sentence case on every string: macOS uses title case for buttons and menus (Jakob's law and H4 decide).
- Awwwards and Apple Design Award as the bar for product UI: a marketing register, not a usability standard.
- Unsourced numbers (a heavier landing CTA, labels at half the button height, a five-size type cap, a 0.97 press scale and others) are kept as guidelines, not checks: [craft-guidelines.md](craft-guidelines.md) G01-G14, severity 1 at most, never a grade cap.

impeccable's Apache-2.0 license asks that a NOTICE travel with copied text. Nothing is copied, so no NOTICE is shipped; if you later quote it, add one.
