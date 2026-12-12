# Craft guidelines (G01-G14)

Practitioner rules of thumb with numbers attached. They are useful and often right, but none comes with published evidence, so they sit in their own tier with fixed limits:

- **Severity 1 at most.** A guideline miss is polish (P3). It never caps a grade, never becomes P0 or P1, and never lowers a WCAG or platform item.
- **The evidence-labelled check decides.** Where a guideline overlaps a WCAG item, a platform item or a motion check, that check sets the threshold and the guideline is only advice inside it. Touch targets stay at the platform floors; M07 and M09 still decide when stagger or exit timing is a finding.
- **A documented choice wins.** If the brand or design system documents a different value on purpose, do not file it.
- **Ranges, not targets.** The number marks roughly where problems start. A value just outside it is not a finding; a clear miss that the screenshot shows is.
- **Filing.** File under the item named, with `evidence` starting `guideline G-id:` plus the measurement. Never use a G-id as `rule`, and never as `also` on a WCAG item.

| id | Guideline | Measure | File under |
|---|---|---|---|
| G01 | Space between groups is at least about twice the space inside a group | Gaps from the DOM or measured boxes | `law-of-proximity` |
| G02 | Each column has two or three strong vertical alignment lines; more reads ragged | Count distinct left edges of text and controls per column | H8 |
| G03 | About five text sizes or fewer on one screen | Distinct computed font sizes in visible text | H4, also `cognitive-load` |
| G04 | App UI text stays at about 12 px or larger; captions and legal text included | Smallest computed font size in visible text | `cognitive-load` |
| G05 | A button's label is roughly half the button's height | Label line height against button height | H4 |
| G06 | One accent color does the "act here" job; other hues carry a meaning, not decoration | Count distinct saturated hues on controls | `von-restorff-effect` |
| G07 | Color area splits roughly 60 / 30 / 10 between the dominant, secondary and accent colors | Pixel share by color cluster on a full-page capture | H8 |
| G08 | On a landing page, the primary call to action is clearly heavier than any secondary one, about 1.5 to 2 times its visual weight | Compare area and contrast of the primary and secondary buttons | `von-restorff-effect` |
| G09 | Pointer-only (desktop) hit areas are about 40 px; touch targets follow the platform items | Measured boxes on the 1280 and 1440 captures | `fittss-law` |
| G10 | Hover never changes font weight (it reflows the text around it) | Computed `font-weight` on `:hover` against rest | H4 |
| G11 | Press feedback scales to about 0.97 and never below 0.95 | Computed transform on `:active` | H1 |
| G12 | Exits run about 20 to 30% shorter than their entrance | Durations from keyframes; M09 decides whether it is a finding | `doherty-threshold` |
| G13 | List stagger about 40 to 70 ms per item | Delay between rows; M07's 500 ms total decides whether it is a finding | `cognitive-load` |
| G14 | A toast stays up long enough to read: about 250 ms per word on top of a base of a second or two, and at least about 5 s when it offers Undo | Visible duration against word count | H1, also H3 for Undo |

## Source

Paraphrased from [LemonFace0309/charles-skills](https://github.com/LemonFace0309/charles-skills) by Charles Liu (MIT): charles-design-principles, charles-design-tips, charles-polish, charles-ux-animation, charles-unslop and charles-color-analysis. The design tips credit Dan Liu's text-layout and color threads and Emil Kowalski's interaction rules. None of the numbers above cites a study; they are the authors' practice and taste, labelled here as **house heuristics**.
