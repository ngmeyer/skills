# Header pass (N01-N10)

Native and web app screen headers: the navigation bar, the large title, the back control, and any controls pinned to the top or bottom chrome of a screen. Run it on every captured app screen that has a header; a marketing page with a site nav uses only N08 and N09.

These rules came from a real app review where every one of them was a tester complaint. Each is a common miss that a still screenshot can show.

## Filing

File each miss under the law, heuristic, or SC named below, with the N-id in `also` (never as `rule`). Start `evidence` with `header:` plus the screen, the viewport, and what the header shows. Severity 2 on a primary-task screen, 1 elsewhere, unless the row says otherwise. A header that hides or breaks the way back (N04) on the primary path is severity 3.

## Checks

| Id | Check | Fails when | File under | Fix |
|---|---|---|---|---|
| N01 | One header | Two stacked title bars, an empty band above the title, or a title repeated in the nav bar and again in the body. | `H8`, also `aesthetic-usability-effect` | One header per screen. The large title sits directly under the safe area and collapses into the nav bar on scroll. Delete the duplicate. |
| N02 | The title names this screen's content | A detail screen titled with its type ("Signal", "Item", "Details") instead of the thing shown ("Exclusion for misconduct"); a tab titled with a vague verb ("Find", "Calls") where a noun the user would search for exists. | `H2`, also `jakobs-law` | Put the specific name in the title. The parent's name belongs on the back control, not in the title. |
| N03 | Back goes up, not sideways | Back steps through siblings like Previous, or returns somewhere other than the screen the user came from. | `H3`, also `H4` | Back returns to the parent list, labeled with the parent's name. Sibling paging (Previous and Next) is a separate control. |
| N04 | The way back stays visible | A long title truncates or pushes out the back label, leaving a bare chevron, or the title itself is cut off with an ellipsis. | `H3`, also K03 | Keep the back label. Let the title wrap to two lines or use the platform's large-title style; never truncate the back label first. Test with the longest real title in the data. |
| N05 | Consistent alignment | Titles, back controls, and trailing actions sit at different positions or baselines across screens of the same level, or an inline title is neither centered nor leading as the platform expects. | `H4`, also `law-of-common-region` | Use the platform nav bar. iOS: large titles leading, inline titles centered. Android: leading. Same across every screen of the level. |
| N06 | Persistent controls don't move | Progress, Next, Submit, or a counter jumps when content above or below it expands (an explanation appears, an answer is chosen). | `H4`, also `fittss-law` | Pin step progress and step navigation in the header or a fixed bottom bar, outside the scrolling content, so expanding content never shifts them. |
| N07 | Controls in the header have room | A header control touches another control, a progress bar, or the safe-area edge; a forward action is not trailing. | `fittss-law`, also `2.5.8` when a target under 24 by 24 px results | At least 8 pt between header controls and any bar under them. Forward actions (Next, Done, Save) trailing, back leading. |
| N08 | Header text uses system sizes | Header and title text uses fixed custom sizes that ignore Dynamic Type or the user's font setting, or mixes several custom sizes on one screen. | `1.4.4`, also `H4` | Use the platform text styles (iOS Dynamic Type, Android `sp` with the Material type scale, web `rem`). Check at the largest accessibility size: the title wraps and the back control stays. |
| N09 | Chrome doesn't leak content | Scrolling content shows beside, through, or below a floating tab bar or header, or is sliced by a hard horizontal line at its edge. | `H8`, also `aesthetic-usability-effect` | Make the bar full width and pinned to the safe area, with either an opaque fill or the platform's blur material. Fade content under the edge instead of clipping it with a hard line. Check in light and dark mode. |
| N10 | Header settings use native controls | A setting in a screen header or settings list uses a tall custom toggle or a custom picker where a standard switch or segmented control fits. | `jakobs-law`, also `H4` | A standard switch for on/off; a segmented control for 2 to 4 exclusive options (for example Appearance: System, Light, Dark). |

## Detection

- Capture each screen at its top, after a scroll, and after the interaction that expands its content (answer a quiz question, open an explanation). Compare the header control positions across the three: any move beyond 1 pt is N06.
- Open the detail screen for the longest title in the real data (sort the dataset by title length), at the narrowest captured width and at the largest accessibility text size. That is the N04 and N08 test; a short demo title proves nothing.
- Tap back from a detail screen reached by paging (Next twice) and check where it lands: that is N03.
- Screenshot-only runs cannot check N03 or N06 unless the capture includes the before and after frames. Mark them not checked, never guess.

## Gotchas

- A short category label in the back control is correct, not an N02 miss.
- A scrolling title that collapses into the nav bar is one header, not two.
- The platform's blur material over the tab bar is N09-correct even though content is faintly visible through it; only un-blurred content showing around or through the bar fails.
