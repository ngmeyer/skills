# WCAG 2.2 AA basics and platform targets

Two scored sections. Any WCAG 2.2 AA failure is at least P1 (impeccable's convention, see [sources.md](sources.md)), and caps the grade at C.

## WCAG items (`scores.wcag`, keyed by SC number)

Deterministic tools supply most of these: an axe-core scan per route via `@axe-core/playwright`, Lighthouse, and measured boxes. Their failures are findings with `confidence: 1.0`.

| SC | Check | Notes |
|---|---|---|
| 1.1.1 | Non-text content has a text alternative | Icon-only buttons need a name |
| 1.3.1 | Info and relationships: labels tied to inputs, headings are headings | Placeholder is not a label |
| 1.3.5 | Identify input purpose: inputs collecting the user's own data (name, email, tel, address, username, password, cc-*) carry the matching `autocomplete` token | Missing or wrong `autocomplete` is a failure; needs DOM |
| 1.4.1 | Use of color: status, errors, required marks, selected states, chart series and links in body text are told apart by something besides color | Level A. Check a greyscale render and a deuteranopia simulation of each screen: anything that stops being distinguishable fails. A link inside a paragraph needs an underline, or 3:1 against the surrounding text plus a non-color cue on hover and focus. [Understanding 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) |
| 1.4.3 | Contrast at least 4.5:1 body, 3:1 large text | Measure; do not eyeball. Text over a photo or video: sample the worst pixels under the text box at each viewport ([imagery.md](imagery.md) I01) |
| 1.4.4 | Resize text: the page can zoom to 200% | A viewport meta tag with `user-scalable=no` or a `maximum-scale` below 2 fails, read from the DOM with `confidence: 1.0`. [Understanding 1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) |
| 1.4.5 | Images of text: words are live text, not baked into a picture | Logos and screenshots of the product's own UI are exempt ([imagery.md](imagery.md) I02) |
| 1.4.10 | Reflow at 320 CSS px with no two-way scroll | Capture a 320 wide shot |
| 1.4.11 | Non-text contrast 3:1 for controls and focus rings | |
| 1.4.13 | Content on hover or focus: a tooltip, popover or menu that appears on hover can be dismissed with Esc without moving the pointer, can itself be hovered, and stays until dismissed | Tab to each hover trigger and press Esc; move the pointer onto the popup. Content that only hover can reveal also fails 2.1.1. [Understanding 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html) |
| 2.1.1 | Everything works from the keyboard | Needs DOM; n/a on screenshot-only runs |
| 2.2.2 | Pause, stop, hide: auto-playing motion over 5 s, or auto-updating content, shown alongside other content has a control | Level A. Needs interaction or video; n/a on screenshot-only runs. [Understanding 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html); motion.md M23 |
| 2.3.1 | Three flashes or below threshold | Level A. A failure is also P0 (safety). Needs video; n/a on screenshot-only runs. [Understanding 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold) |
| 2.4.7 | Focus visible | |
| 2.4.11 | Focus not fully hidden by sticky headers or cookie bars | Tab through after sticky bars settle (motion.md M25). [Understanding 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) |
| 2.5.8 | Target size at least 24x24 CSS px, or the spacing exception | [Understanding 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) |
| 3.3.1 | Errors identified in text | |
| 3.3.3 | Error suggestion: when the fix is known ("use the format MM/YY", "the passwords don't match"), the message says it | A bare "Invalid" fails when the form knows what it wanted. [Understanding 3.3.3](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html) |
| 4.1.2 | Name, role, value for custom controls | |

**Native and Flutter apps.** Several checks are written in web terms. Use these equivalents and say so in `evidence`:

| Web check | Native and Flutter equivalent |
|---|---|
| 1.3.1 error tied by `aria-describedby` | The error is the field's own error text (`InputDecoration.errorText` in Flutter), not only a snackbar or a block elsewhere; a snackbar alone fails 1.3.1, an announced error with no field link passes 3.3.1 |
| Focus after a failed submit (`document.activeElement`) | The first invalid field takes focus (`FocusNode.requestFocus`), or an announced summary names the fields |
| 1.4.4 viewport zoom | The system text size: render at 200% text scale (`textScaler` in a test, Larger Text on iOS, Font size on Android) and check nothing clips, overlaps or truncates the primary task |
| 1.4.10 reflow at 320 CSS px | Render at the narrowest supported phone width with large text on |
| 1.4.13 and sticky hover | n/a on touch-only targets; apply to iPad pointer and desktop builds |
| Every tappable control has a name (4.1.2) | Flutter `labeledTapTargetGuideline`; a full-screen tap catcher (a keyboard-dismiss `GestureDetector`) fails it unless excluded from semantics |

Craft guidelines measured in px (G03-G05, G09) use logical pixels on native and Flutter.

Spec: [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [What's new in 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/). Score only the SCs you could check; list the rest as `n/a` with `reason: "screenshot-only"` or the missing tool. Never guess a code-dependent check from pixels.

## Platform items (`scores.platform`)

| id | Rule | Applies to | Source |
|---|---|---|---|
| touch-target-44 | Every tappable control is at least 44x44 px; WCAG's 24 px is the legal floor, not the goal | web-mobile, web-tablet | house floor |
| ios-input-16 | Text inputs, selects and textareas compute to at least 16 px at phone widths, or iOS Safari zooms the page when one is focused | web-mobile | house floor (WebKit behavior); fix the font size, never by disabling zoom (that fails 1.4.4) |
| thumb-zone | Primary action of the screen sits in the lower half on phones, or is reachable without a regrip | phones | fittss-law |
| ios-hit-44pt | Hit region at least 44x44 pt (60x60 pt on visionOS) | ios | [Apple HIG: Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) |
| android-target-48dp | Targets at least 48x48 dp, about 8 dp between targets, pointer targets at least 44 dp | android | [M3 target sizes](https://m3.material.io/foundations/designing/structure), [Android touch targets](https://support.google.com/accessibility/android/answer/7101858) |
| safe-area | Content and controls clear notches, home indicator, and system bars | ios, android | [Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout) |
| flutter-tap-target | `androidTapTargetGuideline` and `iOSTapTargetGuideline` pass | flutter | [flutter_test](https://api.flutter.dev/flutter/flutter_test/androidTapTargetGuideline-constant.html) |
| flutter-labeled-tap | `labeledTapTargetGuideline` passes | flutter | [flutter_test](https://api.flutter.dev/flutter/flutter_test/labeledTapTargetGuideline-constant.html) |
| flutter-text-contrast | `textContrastGuideline` passes | flutter | [flutter_test](https://api.flutter.dev/flutter/flutter_test/textContrastGuideline-constant.html) |

Mark items for other platforms `n/a` with `reason: "platform not in target"`. A Flutter `meetsGuideline` failure is hard evidence: `confidence: 1.0`. Background: [Flutter accessibility testing](https://docs.flutter.dev/ui/accessibility/accessibility-testing).

## Capture defaults

Viewports 375x812, 768x1024, and 1280x800, plus 1440x900 for marketing pages. Pin color scheme, reduced motion, and device profiles per run and record them in `target.capture`; a diff across different capture settings is not a diff. Sources: Playwright [screenshots](https://playwright.dev/docs/screenshots), [emulation](https://playwright.dev/docs/emulation), [accessibility testing](https://playwright.dev/docs/accessibility-testing); [axe-core](https://github.com/dequelabs/axe-core); [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview).
