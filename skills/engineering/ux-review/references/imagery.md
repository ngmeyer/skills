# Imagery pass (I01-I10)

A page looks made when it shows the real thing: the place, the food, the object, the hands at work, the product running. It looks generated when it shows a gradient box, a drawing of the thing, or a heading with nothing under it. This pass grades how a page uses pictures, and it pushes toward **more and bigger real imagery, done well**, not toward less. The ideas come from Hallmark's imagery rules (see [Sources](#sources)); the checks and filing are ours.

The imagery pass runs on every captured screen that carries a photograph, a video, a product screenshot, or a section background, and on any page whose subject is physical (a place, food or drink, an object, a craft, an event, people at work). A check the capture cannot show (pixel contrast on a token-only run, LCP on a screenshot-only run) is reported as not checked, never guessed.

**Filing.** I-ids are not scored items and are **never a `rule`**. File each miss under the item it breaks, as `rule`: the WCAG SC when one fails (`1.4.3`, `1.4.5`, `1.1.1`, `1.4.10`), otherwise the law or heuristic the table names. Put the I-id, and any slop tell it matches, in `also`. Start `evidence` with `imagery:` followed by the measurement (contrast ratio and where it was sampled, image px vs. displayed px, share of page height, viewport). Weights stay 35/25/25/15; imagery is not a fifth section.

## Rich imagery is craft, not a finding

Never file a picture for being big, full-bleed, or behind text. A full-screen hero photograph with the head set over it, a section with a rich photographic or product background, and large real screenshots are what this pass asks for. They are findings only when one of the checks below fails, and the fix keeps the picture and repairs the check (add the scrim, move the crop, serve the right size). Never recommend removing an on-subject picture to "reduce clutter"; cut a picture only when it fails the deletion test (I05).

Imagery that passes I01, I03, I04 and I07 earns **craft credit** against the surface and layout tells (T08, T10, T11): glass over real imagery that helps legibility, a centered head over a full-bleed photograph on a single-purpose screen, and a stock section order carried by real pictures are considered choices, not template output. Record it in `craft_credit` as the slop pass does.

## Checks

| id | Check | Detect | Rule | Not a finding when |
|---|---|---|---|---|
| I01 | **Text over a picture holds contrast.** Head, body and buttons over a photograph, video or rich background sit on the picture's calmest region, over a scrim from the theme's ink (a gradient from the text's edge at roughly 35-65% opacity, or a solid ink plate), behind the text's side only, at 4.5:1 or better (3:1 for large text) against the worst pixels under the text box, at every captured viewport. Never centered white type over a busy frame with no scrim. | Screenshot with the text hidden (`color: transparent`), sample the image under each text box, take the 5th and 95th percentile luminance, compute the ratio against the text color; repeat per viewport because `object-position` shifts the crop. Screenshot-only: estimate from the shot, confidence 0.8, never 1.0 | `1.4.3` (fails) | The ratio holds at every viewport; a scrim or plate is present and the text is legible over video at its busiest frame |
| I02 | **Text lives in the page, not the picture.** Headlines, prices, captions and buttons are live text layered above the image (a sibling layer, `z-index` above the slot), never baked into the pixels. | DOM: an `<img>` or background whose pixels hold words that are not in the DOM; OCR on the shot | `1.4.5` | Logos and the product's own UI inside a screenshot |
| I03 | **The hero picture is served to load first and look sharp.** The largest image on the first screen (the LCP) is not `loading="lazy"`, carries `fetchpriority="high"`, has `srcset` and `sizes` matching the layout, and a full-bleed source of about 2400 px or more on the long side; every other image is lazy; every frame reserves its box (`aspect-ratio` or fixed height) so nothing shifts. | DOM attributes; Lighthouse LCP element and CLS; natural vs. rendered width at 1440 and 1920 | `doherty-threshold` (load), `aesthetic-usability-effect` in `also` when soft | The page has no picture in the first screen |
| I04 | **The crop keeps the subject.** `object-fit: cover` with an `object-position` that keeps the face, product or action in frame at every captured viewport; never stretched, never letterboxed by accident, never a subject cut off on mobile. | Compare crops across viewports; `object-fit` and `object-position` in computed styles | `aesthetic-usability-effect` | An abstract texture with no subject |
| I05 | **Pictures earn their place, big.** Each photograph is on the section's subject and passes the deletion test (remove it and the screen loses a fact). A photograph spans at least about half the content width and roughly 440 px tall, or runs full-bleed; at thumbnail size it reads as clip art (a true set of four or more may run smaller, each with its fact). On a physical-subject page the hero picture is the largest thing on the first screen (full-bleed behind the head, or 60-75% of the screen tall beside it). | Visual; rendered image boxes vs. container; the page's subject from the primary task | `aesthetic-usability-effect`, with T26 or T27 in `also` when they match | Word-led pages (docs, an API, a CLI, a manifesto about an idea); software where the product UI leads and is shown large |
| I06 | **Pictures are balanced with the material.** Below the hero, photographs take about a third of the page height or less at 1440 (up to about 45% on a photographic or portfolio layout; product screenshots don't count), and two photograph-led sections never run back to back: a section the type, color or product carries alone sits between them. | Visual; sum of image box heights vs. page height | `H8` | A gallery or portfolio whose primary task is looking at the pictures |
| I07 | **One treatment, one frame.** Every photograph shares the theme's treatment (natural, warm, muted, mono, duotone or tint from tokens) and frame (the theme's radius, an inset ink outline about 6-10%, its texture if any); never a border and a wide shadow together; never a drawn browser bar, device frame or notch around a screenshot. | Computed `filter`, `mix-blend-mode`, radius, border and shadow per image; visual | `law-of-similarity`, with T25 in `also` for drawn chrome | A deliberate before/after or a user-supplied gallery |
| I08 | **Alt text matches the picture's job.** A content photograph has alt text that says what it shows; a decorative full-bleed background behind text is `alt=""` or a CSS background, so a screen reader is not read the scene twice. | DOM; axe `image-alt` | `1.1.1` | n/a |
| I09 | **The first screen holds the hero, picture and all.** At 1280x800, the headline, one sentence and the primary action are visible without scrolling, even with a full-bleed image behind or beside them; the picture never pushes the action below the fold. | 1280x800 capture; bounding boxes of head, lead sentence and primary button | `selective-attention` | Single-purpose screens with no hero (login, checkout, app views) |
| I10 | **A rich background, not an empty one.** A section background is a real picture, the product, the theme's color or texture, or plain paper; never an empty wash, gradient field, mesh, orb or aurora standing in for a picture, and never a picture slot that shows only its loading color. | Visual; computed backgrounds; image slots with no loaded image | `aesthetic-usability-effect`, with T24 in `also` | A documented brand texture behind real content; a loading wash before the image paints |

## Severity

- I01 and I02 are WCAG failures when they fail: P1 at least, and the grade caps at C (see SKILL.md). I08 the same when it fails 1.1.1.
- I09 is severity 3 when the primary action of a marketing or signup page is below the fold at 1280x800, else 2.
- I03 is severity 2 when LCP is over 2.5 s or the hero is visibly soft at 1920, else 1.
- I04-I07 and I10 are craft checks: severity 1, or 2 when the slop band is `template-grade`.

## Fix lookup

- **Scrim:** a `linear-gradient` from the theme's ink at about 35-65% on the text's side only, or a solid ink plate when the theme refuses gradients; move the text to the picture's calmest region before darkening it more.
- **Layering:** text in a sibling layer above the image slot (`z-index: 2` over the image's 1), never inside the `<img>` or the slot.
- **Delivery:** the hero image gets `fetchpriority="high"` and no `loading="lazy"`, a `srcset` with a 2400 px or larger source, `sizes="100vw"` full-bleed (or the column's width), and an `aspect-ratio` on its frame; everything else gets `loading="lazy"`.
- **Crop:** `object-fit: cover` plus an `object-position` per breakpoint when the subject drifts.
- **Too small or off-subject:** set it bigger (half the width or full-bleed) or cut it and set its fact large in type. Replace stock or mock pictures with real ones: the user's photographs, screenshots of the real product, or a properly licensed photograph of the actual subject, credited.

## Sources

| Source | License | Used for |
|---|---|---|
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) (`references/imagery.md`, The Floor) | MIT, Copyright (c) 2026 Hallmark contributors | Show the real thing, the deletion test, big-or-not-at-all sizing, photo balance, text over a photograph on a scrim at 4.5:1, text layered above the slot, one treatment and frame, hero image delivery, the empty picture and drawn stand-in rules. Paraphrased, no text copied |
| W3C WCAG 2.2 Understanding: [1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum), [1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text), [1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content) | cited | Contrast over images, images of text, alt text |
| [web.dev: Optimize LCP](https://web.dev/articles/optimize-lcp) | cited | Hero image priority, no lazy LCP, reserved boxes |
