# Nielsen's 10 heuristics (H1-H10)

Definitions: [NN/g, 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/). Score each 0-4 per screen (4 = fully satisfied) or `n/a` with a reason. Totals renormalize over applicable items, the approach impeccable's critique uses (see [sources.md](sources.md)).

| id | Heuristic | What to look for |
|---|---|---|
| H1 | Visibility of system status | Loading, saving, progress, and success are shown promptly |
| H2 | Match between system and the real world | User vocabulary, not internal jargon; natural ordering |
| H3 | User control and freedom | Undo, cancel, back, and a clear exit from every modal or flow |
| H4 | Consistency and standards | Same words and patterns for the same thing; platform conventions |
| H5 | Error prevention | Constraints, confirmations for destructive actions, forgiving inputs |
| H6 | Recognition rather than recall | Options and needed info are visible, not memorized |
| H7 | Flexibility and efficiency of use | Shortcuts, defaults, and bulk actions for frequent users |
| H8 | Aesthetic and minimalist design | Nothing competes with the primary task |
| H9 | Help users recognize, diagnose, and recover from errors | Plain-language error at the field, with the fix, input preserved |
| H10 | Help and documentation | Help is findable and in context when it is needed |

## Checks with a detection method (1.3)

Specific, testable patterns behind the heuristics. Each files under the item named, with the rest in `also`. Capture the states they need: a failed submit with empty and malformed required fields, a zero-data screen, a filter with no results, and a touch-profile tap on hover-styled elements.

| Check | Detect | File under | Default severity |
|---|---|---|---|
| Submit disabled to hide what is missing | With required fields empty, the submit control has `disabled` or `aria-disabled` and nothing says which field blocks it | H9, also `3.3.1` | 2; 3 on signup or checkout |
| Errors at the wrong moment | An error shows on each keystroke before the field was ever left, or only after submit with no link back to the field | H9 | 2 |
| Focus lost after a failed submit | After submitting invalid input, `document.activeElement` is neither the first invalid field nor an error summary that links to the fields | H9, also `3.3.1` | 2 |
| Error not tied to its field | The message has no `aria-describedby` (or equivalent) link from the input | `1.3.1`, also H9 | P1 (WCAG) |
| Destructive action beside the safe one | Delete, discard or cancel-subscription sits next to Save or Confirm, in the same style, with no confirm or undo | H5, also `fittss-law` | 3 |
| Confirm dialog for a reversible action | A routine, reversible delete asks "Are you sure?" instead of acting and offering Undo for long enough to use it (about 5 s is a common floor, **house heuristic**) | H3 | 1 |
| Bare decision labels | Buttons that decide something read only OK, Yes, Submit or Confirm instead of the outcome ("Delete project") | H2, also H4; `delegate_to: "write-well"` | 1; 2 on destructive dialogs |
| Empty state with no cause or way out | A zero-data, no-results, error or no-permission state does not say what is empty, why, and offer one action matched to that cause. A filtered-empty state with no "clear filters". One message serving several causes | H10, also H1, `paradox-of-the-active-user` | 2; 3 on the first run of the primary task |
| Sticky hover on touch | A hover style stays on after a tap on a touch profile, because hover rules are not inside `@media (hover: hover) and (pointer: fine)` | H4 | 1 |

## Overlap rule

Many heuristics overlap with laws (see the "Often also" column in [laws.md](laws.md)). When one problem touches both, file ONE finding: put the most specific item in `rule` and the rest in `also`. The finding then lowers every item it is linked to. Two findings for one problem double-count the severity in the ranking and break the diff when only one of them gets fixed.

## Severity (finding scale, higher is worse)

From [NN/g severity ratings](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/), weighing frequency, impact, and persistence:

| severity | Meaning |
|---|---|
| 0 | Not a usability problem (do not file it) |
| 1 | Cosmetic; fix if time allows |
| 2 | Minor; low priority |
| 3 | Major; important to fix |
| 4 | Catastrophe; must fix before release |

Do not mix this up with the item score, where higher is better.
