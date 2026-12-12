# Slop tell catalog (T01-T42)

**Weights are a starting point, calibrate.** They are adapted from the IOV Labs tell weights (hankimis/ai-design-tells), where higher is a stronger signal; tells with no IOV weight got a proposed one. Style weights sum to 164 (T24-T28, the imagery tells from Hallmark, added 19 in 1.2; T29-T33 added 13 in 1.3; T34-T42, the template-chrome and copy tells, added 33 in 1.4).

**Tells go stale.** The catalog describes what unedited model output looks like now, and that moves as the models change. Each tell carries the release that added it; recheck the list against fresh model output about every three months and retire tells that no longer appear (practice from unslop, see Sources). Proof tells (marked P0) carry no weight: they gate, they do not score, and T14-T16 reach P0 only under the unsourced-claim guard in SKILL.md. Detect: `tokens` = CSS and design tokens, `styles` = computed styles, `DOM`, `visual` = screenshots, `copy` = visible text, `ask` = a source from the caller or `proof.json`.

| id | Tell | Family | Detect | Wt | False-positive guard (craft credit) |
|---|---|---|---|---|---|
| T01 | "House indigo": Tailwind indigo-500 or violet as the primary or accent | color | tokens | 9 | An established brand purple, documented and used consistently |
| T02 | Purple-to-blue gradient washes; gradient text in headlines | color | tokens | 7 | The gradient is a documented brand asset |
| T03 | Inter-only or system-default type with no contrast in the scale | type | styles | 9 | Inter with a deliberate scale, weights, and spacing |
| T04 | Three identical feature cards: icon tile, heading, two lines | layout | visual | 8 | Genuinely three parallel items, each with its own visual |
| T05 | Emoji as bullets or icons | iconography | DOM | 6 | Emoji is the product's voice and is not standing in for icons |
| T06 | Sparkle icon and "AI-powered" badges | iconography, copy | DOM, copy | 5 | AI is the product and the badge says what it does |
| T07 | Stock icon set only, used as decoration, no custom iconography | iconography | DOM | 4 | Icons are functional controls |
| T08 | Reflexive glassmorphism (`backdrop-filter` panels) | surface | tokens | 4 | Overlay on real imagery where the blur helps legibility |
| T09 | One radius and one soft shadow everywhere; cards inside cards | surface | tokens | 4 | Radius and elevation system documented in tokens |
| T10 | Everything centered, no grid tension | layout | visual | 5 | n/a on single-purpose pages (login, 404, checkout) |
| T11 | Stock section order: hero, logos, three features, testimonials, three-tier pricing with a highlighted middle, FAQ, CTA, email signup | layout | visual | 5 | Counts only with at least two other style tells |
| T12 | Vague hero copy ("unlock the power of", "elevate", "seamless", "revolutionize", "the AI-powered X for modern Y") | copy | copy, delegate | 6 | None. Always a specific claim instead |
| T13 | Em-dash habit in UI copy | copy | count, delegate | 4 | Long-form editorial pages; follow the copy skill's budget |
| T14 | Testimonials with no source, or a testimonial wall with stock avatars | proof | visual, ask | P0 | Each quote sourced in `proof.json` |
| T15 | "Trusted by" logo strip with no customer relationship on file | proof | visual, ask | P0 | Real customers, with permission on file |
| T16 | Implausible or unsourced stats ("10,000+ teams", animated counters) | proof | copy, ask | P0 | A sourced number with a date |
| T17 | Template chrome: tracked all-caps eyebrows and small-caps labels, "A · B · C" meta strings, mono labels, an arrow on every button or glued to link text, one colored or one italic word in a roman headline, decorative status dots, 01/02/03 on things that are not a sequence | type, layout | DOM, visual | 4 | Used once, on purpose |
| T18 | The same fade-and-slide-in on every section | motion | DOM | 3 | Sparing, and honors reduced motion |
| T19 | No hover, focus, or active states (an untouched component-kit default) | states | DOM, a11y | 7 | None. P1 when focus is missing (also `2.4.7`) |
| T20 | Fake terminal or code-window hero on a product that is not a developer tool | layout | visual | 3 | Developer tool where the terminal is the product |
| T21 | A form that shows success but stores or sends nothing | proof, flow | test submit | P0 | None |
| T22 | Gray text on colored backgrounds; an icon tile above every heading | color, layout | contrast calc | 3 | None. P1 when contrast fails (also `1.4.3`) |
| T23 | Over-corrected "anti-slop" defaults: cream with a serif and terracotta, near-black with acid green, broadsheet hairlines | color, type | tokens | 3 | The look is brand-documented |
| T24 | Empty picture: a gradient wash, mesh, orb, aurora or blob field where a picture should be or behind the head; a picture slot showing only its loading color | imagery | visual, tokens | 5 | A documented brand texture behind real content; a loading wash before the image paints |
| T25 | Drawn stand-ins: illustration packs (unDraw, Humaaans, Storyset), 3D blobs, isometric scenes, SVG or CSS drawings of objects or people past icon size, a drawn browser bar or device frame around a screenshot | imagery | visual, DOM | 4 | Commissioned illustration that is the brand, documented and used throughout |
| T26 | Mock or stock in place of the real thing: a hand-built mock of a product that exists and could be screenshotted, or a generic stock photo (laptop on a desk, city at night, handshake, smiling team) that fails the deletion test | imagery | visual | 4 | Pre-launch product with no screens yet, samples marked as samples |
| T27 | Timid imagery: the subject is physical (a place, food or drink, an object, a craft, an event, people at work) and the page shows no photographs, or only thumbnails | imagery | visual | 4 | n/a on word-led pages (docs, an API, a CLI) and on software where the product UI leads and is shown large |
| T28 | Counting device: a row or grid of identical marks standing for a quantity | imagery, layout | visual, DOM | 2 | A real chart of real data |
| T29 | Colored glow: a tinted `box-shadow` or blur halo around cards, buttons or the hero, colored rather than a neutral shadow | surface, color | tokens | 3 | A documented brand glow used on one element |
| T30 | Colored left-bar callouts: a thick accent `border-left` on cards, quotes or notes as decoration | surface | tokens | 2 | A documented callout component with distinct meanings (note, warning) |
| T31 | Announcement pill above the headline ("Introducing", "New", a sparkle) with no real announcement behind it | copy, layout | DOM, visual | 3 | A dated launch linked to its post |
| T32 | Hover lift or scale on cards that are not links or buttons | states | DOM | 3 | None. Also `H4`: the motion promises a click that does nothing |
| T33 | Celebration on a routine action: confetti or a burst for saving a setting or sending a message | motion | DOM, interaction | 2 | A real milestone the user worked toward (first publish, a goal reached) |
| T34 | Tags and pills: small rounded badges with small text (under about 14 px) used as labels, plan or status markers | layout, type | DOM, styles | 5 | A working filter chip, or a real status in a dense app table. A pill above the headline is T31 |
| T35 | Periods in titles: a heading that ends in a period, or a headline built from two clipped sentences ("Plans first. Acts second.") | copy | copy, delegate | 3 | A title that quotes a full sentence |
| T36 | Type by reflex: negative letter-spacing on headlines, a display serif (Instrument Serif and its kind) dropped in for flavor, italics scattered for emphasis | type | styles | 4 | A documented type system that names the face, tracking and italic use |
| T37 | Mono as decoration: monospace labels and subtitles, file-path "code breadcrumbs", ASCII art, on a product that is not a developer tool | type, layout | styles, visual | 4 | Developer tool where the path or the code is the content |
| T38 | Divider and border habit: a hairline between every block, every group in its own bordered container | surface | styles, visual | 4 | Tables and forms where the line separates data |
| T39 | Tint sprawl: many shades and opacities of one color (`/10` fills, `/30` borders, `/90` text) where a few tokens would do | color | tokens | 4 | A documented scale with a named use for each step |
| T40 | Over-detailed fake UI and diagrams: a hand-built panel or diagram with more rows, bars and labels than a reader can take in | imagery | visual | 3 | A real screenshot, or a diagram the copy walks through |
| T41 | Texture by reflex: dithering, squircle tiles | surface, imagery | visual, styles | 2 | The texture is a documented brand asset |
| T42 | Inverted and redundant sentences: copy that leads with the feature and ends on the plan or limit ("Reports are on the paid plan") where it could say what the reader gets, or a line that restates its heading | copy | copy, delegate | 4 | None. Lead with who acts and what they get |

**Template chrome, split out in 1.4.** T34-T42 name tells that T17, T20 and T26 only brushed. File the specific tell when it fits: a pill is T34 (T31 when it sits above the headline), a period in a title is T35, a monospace label is T37. T17 keeps eyebrows, all-caps subtitles and 01/02/03 numbering, and T02 and T24 keep gradient backgrounds.

**Imagery tells and the imagery pass.** T24-T28 are style tells like the rest; [imagery.md](imagery.md) (I01-I10) is the pass that checks pictures that are present, files under WCAG items, laws and heuristics, and gives craft credit for rich imagery done well. A full-bleed photograph behind the head is never a tell by itself.

## Floor checks

Deterministic checks from Hallmark's floor. Each files under an existing item, not as a tell, with the floor check named in `evidence`.

| Check | Detect | File under |
|---|---|---|
| `transition: all`, or animating `width`, `height`, `top` or `left` | Computed styles, stylesheet scan | `doherty-threshold` (severity 1, 2 if it janks the primary task); motion.md for the craft |
| `overflow-x: hidden` or `100vw` widths that hide or cause sideways scroll | Computed styles; 320 px capture | `1.4.10` when content clips or scrolls two ways at 320 px, else `H8` |
| Container and grids stretch at 1920 instead of the gutters growing | 1920 capture: measure and grid track widths | `cognitive-load` (line length past about 90 characters) |
| More than about 80 visible words on one marketing screen, or a hero with more than a headline, one sentence and its actions | Visible-text count per viewport-height band | `cognitive-load`, `delegate_to: "write-well"` |
| A literal color or `font-family` outside the token block | Stylesheet scan | `H4`, with T01 or T03 in `also` when they match |
| Neutrals that lean both warm and cool | DOM color inventory in OKLCH: grey surfaces and text with hues on both the warm and cool side | `H4` (severity 1, **house heuristic**) |
| Near-duplicate color tokens | Two tokens within about 0.02 of each other in OKLCH, used for the same role | `H4` (severity 1, **house heuristic**) |
| Numbers that do not line up | Numeric table columns left-aligned or in proportional figures (no `tabular-nums`) | `H4` (severity 1) |

## Sources and attribution

Ideas below are paraphrased; no text is copied unless marked.

| Source | License | Used for |
|---|---|---|
| [hankimis/ai-design-tells](https://github.com/hankimis/ai-design-tells) and the [IOV Labs paper](https://labs.iovstudio.kr/papers/ai-design-tells.pdf) | MIT, Copyright (c) 2026 Han Kim / IOV Labs | Tell families, starting weights, the 0-100 score idea, craft credit |
| [Gesso-Build/skills](https://github.com/Gesso-Build/skills/blob/main/skills/anti-slop/references/rules.md) | MIT, Copyright (c) 2026 Gesso Build, Inc. | Per-rule cap, 1-2 / 3-6 / 7+ bands, em-dash advisory mode, optional `check --json` pre-pass |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT, Copyright (c) 2026 Hallmark contributors | Fresh-context reviewer, template chrome, dead forms; in 1.2 the imagery tells T24-T28, the floor checks, and the imagery pass ([imagery.md](imagery.md)) |
| [Ferousco-dev/anti-slop-design](https://github.com/Ferousco-dev/anti-slop-design) | MIT, Copyright (c) 2026 Feranmi (AppMD) | Regression-to-the-mean framing, the over-correction warning |
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | MIT, Copyright (c) 2026 Miqdad Badjuber | Splitting findings by concern so copy is delegated |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | Optional `detect --json` pre-pass; tell ideas (gradient text, radius, gray on color). Paraphrased only, so no NOTICE is carried |
| [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Apache-2.0 | The list of next-generation defaults behind T17 and T23. Paraphrased only |
| [febbhav/signs-of-ai-design](https://github.com/febbhav/signs-of-ai-design) | No license asserted: cited, not copied | Tell ideas and false-positive notes, paraphrased |
| [16 CFR Part 465](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465) | US federal rule | The legal basis for treating fake reviews and testimonials as P0 |
| [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | CC BY-SA, cited | The "signs, not proof" framing; copy tells T12 and T13 |
| [LemonFace0309/charles-skills](https://github.com/LemonFace0309/charles-skills) (charles-unslop, charles-color-analysis, charles-design-principles) | MIT, Copyright (c) 2026 Charles Liu | In 1.3: tells T29-T33 and the color floor checks, paraphrased |
| "20 AI design slop indicators", a short video by a designer posting as charles.unemployed (2026), likely the author of charles-skills | No license asserted: cited, not copied | The checklist behind T34-T41, paraphrased |
| [heydamir/unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, via charles-unslop | CC BY 4.0, credited | The dated signs list and the three-month recheck; T29-T33 ideas, paraphrased |
