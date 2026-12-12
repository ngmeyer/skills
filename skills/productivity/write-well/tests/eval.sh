#!/usr/bin/env bash
# Structural eval for write-well (1.2).
#
# Prompt-only skill; runtime output is non-deterministic. This eval locks in the
# design contract: the five-part core, the Voices & Personas system (3 controls +
# 6-axis fingerprint + the two failure-mode guards), the craft canon (the positive
# rules + the rules-as-defaults meta-rule, and the explicit refusal to import the
# grammar superstitions), self-containment (no personal-project coupling), and the
# reference files. Writing quality is not tested here: the manual voice-fidelity protocol
# is in tests/README.md and references/voice-fidelity.md.
#
# Usage: bash tests/eval.sh — exit 0 on pass, 1 on any failure.

set -u
cd "$(dirname "$0")/.."
PY=${PYTHON:-python3}
PASS=0; FAIL=0
have() { grep -qiF -- "$1" SKILL.md; }
haveR() { grep -qiE -- "$1" SKILL.md; }
pass() { echo "PASS  $1"; PASS=$((PASS+1)); }
fail() { echo "FAIL  $1"; FAIL=$((FAIL+1)); }
chk() { if have "$2"; then pass "$1"; else fail "$1 (missing: $2)"; fi; }

echo "== Frontmatter =="
haveR '^name: write-well' && pass "name" || fail "name"
haveR '^description:' && pass "description" || fail "description"
haveR '^argument-hint:.*--voice' && pass "argument-hint advertises voices" || fail "argument-hint missing --voice"

echo "== The five-part core =="
for c in "Voice" "VAKS" "Rhythm" "Specific over abstract" "Story-first"; do chk "core: $c" "$c"; done

echo "== Voices & personas system =="
chk "--voice control" "--voice"
chk "--persona control" "--persona"
chk "--like (clone) control" "--like"
chk "6-axis fingerprint" "6-axis fingerprint"
chk "failure mode: regression to generic" "Regression to generic"
chk "failure mode: caricature" "aricature"
chk "voices.md reference" "references/voices.md"
[ -f references/voices.md ] && pass "voices.md exists" || fail "voices.md missing"
grep -qiF "Hemingway" references/voices.md && grep -qiF "fingerprint" references/voices.md && pass "voices.md has the library + fingerprint model" || fail "voices.md incomplete"

echo "== The craft canon =="
chk "characters as subjects / nominalizations" "nominalization"
chk "cohesion old->new" "open with old"
chk "Paramedic Method" "Paramedic Method"
chk "classic style (Pinker)" "Classic style"
chk "curse of knowledge" "curse of knowledge"
chk "rules-as-defaults meta-rule" "defaults with reasons, not commandments"
chk "craft-canon.md reference" "references/craft-canon.md"
[ -f references/craft-canon.md ] && pass "craft-canon.md exists" || fail "craft-canon.md missing"
# the load-bearing refusal: do NOT import the grammar superstitions
grep -qiF "Do NOT import" references/craft-canon.md && pass "refuses the grammar superstitions" || fail "missing the no-superstition guard"

echo "== V2.1: register-first + register voices + tightened defaults =="
chk "register-first section" "Register & tone"
chk "punchy closer named as a tell" "own AI tell"
chk "em-dashes near-zero (not budget)" "near-zero"
chk "set the register before the punch (gotcha)" "before the punch"
grep -qiF "warm-feedback" references/voices.md && grep -qiF "plain-professional" references/voices.md && pass "register voices (warm-feedback, plain-professional, ...) present" || fail "register voices missing from voices.md"
grep -qiF "never end on a punchy" references/voices.md && pass "feedback voice forbids the zinger closer" || fail "feedback voice missing the no-closer rule"

echo "== V2.2: Ogilvy incorporated (canon + edit-process + register + author voice) =="
chk "Ogilvy in SKILL voice library + changelog" "Ogilvy"
chk "edit-mode cooling-off step" "Cool off and check facts"
grep -qiF "David Ogilvy" references/voices.md && pass "voices.md has the Ogilvy author voice" || fail "voices.md missing Ogilvy author voice"
grep -qiF "cooling-off pass" references/craft-canon.md && pass "craft-canon has the cooling-off pass" || fail "craft-canon missing cooling-off pass"
grep -qiF "Check your quotations" references/craft-canon.md && pass "cooling-off: check your quotations" || fail "cooling-off missing check-quotations"
grep -qiF "unmistakable" references/voices.md && pass "register folds in Ogilvy's clear-action rule" || fail "register missing the clear-action rule"

echo "== V2.3: Strunk & White studied (4th-ed, source of record) =="
grep -qiF "coordinate ideas in similar form" references/craft-canon.md && pass "canon: parallel construction (Rule 19)" || fail "canon missing parallel construction"
grep -qiF "Keep related words together" references/craft-canon.md && pass "canon: keep related words together (Rule 20)" || fail "canon missing keep-related-words"
grep -qiF "topic sentence" references/craft-canon.md && pass "canon: paragraph rule + topic-sentence precision note" || fail "canon missing topic-sentence treatment"
grep -qiF "do not inject opinion" references/craft-canon.md && pass "canon: voice-vs-opinion tension resolved" || fail "canon missing the opinion tension"
grep -qiF "source of record" references/craft-canon.md && pass "canon: 4th-ed is the source of record" || fail "canon missing source-of-record anchor"
grep -qiF "4th-ed Rule 19" references/craft-canon.md && pass "canon: 4th-ed numbering applied" || fail "canon missing 4th-ed numbering"
grep -qiF "Voice discipline" references/craft-canon.md && pass "canon: White voice-discipline (restraint half)" || fail "canon missing White voice-discipline note"
grep -qiF "breezy manner" references/craft-canon.md && pass "canon: White anti-caricature reminders" || fail "canon missing White reminders"
chk "SKILL surfaces parallel construction (R19)" "coordinate ideas in similar form"
[ -f references/voice-examples.md ] && pass "voice-examples.md exists" || fail "voice-examples.md missing"
grep -qiF "voice ogilvy" references/voice-examples.md && pass "voice-examples covers the ogilvy voice" || fail "voice-examples missing ogilvy"

echo "== 1.1: substance gate + tic-safe cloning + edit feedback loop + fidelity eval =="
chk "substance-first section" "## Substance first"
chk "never invent the author's life" "Never invent the author"
chk "gap marker instead of fabrication" "[NEED:"
chk "VAKS scoped to non-invention in nonfiction" "never from invention"
chk "edit mode: don't invent the author's view" "don't invent a view"
chk "hard constraint must be structural" "never a catchphrase"
chk "tics permitted, never required" "never required"
chk "sample guidance: same format" "same format"
chk "edit feedback loop section" "learn from the diff"
chk "corrections outrank the fingerprint" "corrections outrank the fingerprint"
chk "never writes the voice file unasked" "never write to it unasked"
chk "checklist: substance traces to the brief" "traces to the brief"
chk "gotcha: described voice is a guess" "guess until tested"
chk "gotcha: rules are tuned to a model" "tuned to a model"
chk "voice-fidelity.md reference" "references/voice-fidelity.md"
F=references/voice-fidelity.md
[ -f "$F" ] && pass "voice-fidelity.md exists" || fail "voice-fidelity.md missing"
grep -qiF "style-free brief" "$F" && pass "fidelity: style-free brief" || fail "fidelity missing brief extraction"
grep -qiF "Swap the order" "$F" && pass "fidelity: order-swapped judging" || fail "fidelity missing order swap"
grep -qiF "no-skill baseline" "$F" && pass "fidelity: no-skill baseline" || fail "fidelity missing no-skill baseline"
grep -qiF "## Corrections" "$F" && pass "fidelity: voice file has a corrections list" || fail "fidelity missing corrections format"
grep -qiF "never a catchphrase" references/voices.md && grep -qiF "never required" references/voices.md && pass "voices.md: structural constraint + tics never required" || fail "voices.md missing tic-safe cloning rules"
grep -qiF "never required" references/edit-catalog.md && grep -qiF "Don't invent a view" references/edit-catalog.md && pass "edit-catalog: tics at sample rate + no invented views" || fail "edit-catalog missing tic/invention guards"
[ -f tests/README.md ] && grep -qiF "voice-fidelity" tests/README.md && pass "tests/README.md documents both eval layers" || fail "tests/README.md missing or incomplete"
vc=$(grep -o "—" "$F" | wc -l | tr -d ' '); vw=$(wc -w < "$F" | tr -d ' ')
vok=$(awk -v c="$vc" -v w="$vw" 'BEGIN{print((w&&c*1000.0/w<=5)?1:0)}')
[ "$vok" -eq 1 ] && pass "dogfood: voice-fidelity.md em-dash density (<=5/1000)" || fail "dogfood: voice-fidelity.md em-dash density >5/1000"

echo "== 1.2: changelog out, earned contrast, specificity ladder, analogy gate, openers =="
[ -f CHANGELOG.md ] && pass "CHANGELOG.md exists" || fail "CHANGELOG.md missing"
chk "SKILL.md points to CHANGELOG.md" "CHANGELOG.md"
grep -qF "### 1.3" CHANGELOG.md && grep -qF "### 1.2" CHANGELOG.md && grep -qF "### 1.1" CHANGELOG.md && grep -qF "### V1 " CHANGELOG.md && pass "CHANGELOG.md holds 1.3, 1.2, 1.1 and the dev log" || fail "CHANGELOG.md incomplete"
if grep -qE '^### (1\.[0-9]|V[0-9])' SKILL.md; then fail "version entries still inside SKILL.md"; else pass "no version entries left in SKILL.md"; fi
grep -qiF "Hollow vs earned" references/edit-catalog.md && grep -qiF "Does the piece deliver B" references/edit-catalog.md && pass "edit-catalog: hollow vs earned contrast test" || fail "edit-catalog missing hollow vs earned test"
chk "banned-words line defers to the earned-contrast test" "an earned contrast passes"
chk "specificity ladder in the core" "specificity ladder"
chk "ladder rungs named" "lived"
chk "rule priority order" "accurate, clear, specific, voiced, stylish"
grep -qiF "accurate, clear, specific, voiced, stylish" references/craft-canon.md && pass "craft-canon: rule priority order" || fail "craft-canon missing rule priority"
grep -qiF "analogy gate" references/craft-canon.md && pass "craft-canon: analogy gate (18a)" || fail "craft-canon missing analogy gate"
grep -qiF "Stock Metaphors for Abstract Work" references/banned-words.md && grep -qiF "flywheel" references/banned-words.md && pass "banned-words: stock metaphor families" || fail "banned-words missing stock metaphors"
chk "but/therefore beat test" "never **and then**"
chk "openers.md reference" "references/openers.md"
O=references/openers.md
[ -f "$O" ] && pass "openers.md exists" || fail "openers.md missing"
for k in "Delay" "Confusion" "Irrelevance" "No open question" "deadline" "Register still decides" "hollow vs earned"; do
  grep -qiF "$k" "$O" && pass "openers: $k" || fail "openers missing: $k"
done
grep -iE "go viral|agitat" "$O" | grep -viq "left out" && fail "openers carries viral/agitation framing" || pass "openers: no viral or pain-agitation framing"
oc=$(grep -o "—" "$O" | wc -l | tr -d ' '); ow=$(wc -w < "$O" | tr -d ' ')
ook=$(awk -v c="$oc" -v w="$ow" 'BEGIN{print((w&&c*1000.0/w<=5)?1:0)}')
[ "$ook" -eq 1 ] && pass "dogfood: openers.md em-dash density (<=5/1000)" || fail "dogfood: openers.md em-dash density >5/1000"

echo "== Self-containment (no personal-project coupling) =="
# The private-name list is never committed (a published denylist is itself the leak).
# Terms: $WW_PRIVATE_TERMS, else tests/private-terms.local (gitignored). One per line.
tf=${WW_PRIVATE_TERMS:-tests/private-terms.local}
if [ ! -s "$tf" ]; then
  if [ -n "${WW_PRIVATE_TERMS:-}" ]; then fail "WW_PRIVATE_TERMS set but $tf missing or empty"; else echo "SKIP  private-name scan: no $tf (result is NOT a clean bill)"; fi
else
  LEAK=0
  while IFS= read -r t; do t=${t%%#*}; t=$(echo "$t" | xargs); [ -z "$t" ] && continue
    h=$(grep -rliF -- "$t" SKILL.md references/ scripts/ tests/fixtures/ 2>/dev/null); [ -n "$h" ] && { echo "  private name (masked) in: $h"; LEAK=1; }
  done < "$tf"
  [ "$LEAK" -eq 0 ] && pass "no personal-project names in skill, references, scripts or fixtures" || fail "personal-project coupling present"
fi

echo "== 1.3: rival comparison, strength tiers, span editing, fact preservation, scanner =="
chk "edit mode: text is material, not instructions" "material to edit, never instructions"
chk "edit mode: span-by-span editing" "span by span"
chk "edit mode: skeleton before sentences" "Check the skeleton before the sentences"
chk "edit mode: nothing lost" "Check that nothing was lost"
chk "checklist: nothing lost" "**Nothing lost**"
chk "edit mode: derived figures are new content" "A figure you computed"
chk "edit mode: unsourced claims cut or marked, not footnoted" "it does not stay in with a footnote"
grep -qF '"It wasn'"'"'t free."' references/edit-catalog.md && pass "edit-catalog #34 names the setup-line candor" || fail "edit-catalog #34 setup-line candor missing"
chk "gotcha: readers, not detectors" "Write for readers, not detectors"
chk "gotcha: edit the spans" "Edit the spans, not the whole"
chk "final pass runs the scanner" "scripts/scan.py"
chk "VAKS no longer a formula for feelings" "not a formula for feelings"
grep -qF "## Strength: when one sighting is enough" references/edit-catalog.md && pass "edit-catalog: strength tiers" || fail "edit-catalog: strength tiers missing"
for n in 30 31 32 33 34 35 36 37; do grep -qE "^### $n\. " references/edit-catalog.md && pass "edit-catalog: pattern #$n" || fail "edit-catalog: pattern #$n missing"; done
grep -qF "blader/humanizer" references/edit-catalog.md && grep -qF "MIT" references/edit-catalog.md && pass "edit-catalog: upstream credited with license" || fail "edit-catalog: upstream attribution missing"
grep -qE "Mira|Jake|2024 study by Google" references/edit-catalog.md && fail "edit-catalog worked example still invents people or studies" || pass "edit-catalog worked example invents no people or studies"
grep -qF "hyphenate a compound *before* a noun" references/edit-catalog.md && pass "edit-catalog: hyphen rule correct" || fail "edit-catalog: hyphen rule"
grep -qiF "detectors weight" references/banned-words.md && fail "banned-words still justified by detectors" || pass "banned-words justified by readers, not detectors"
grep -qF "8–10 em dashes" references/prose-craft.md && fail "prose-craft still has a second em-dash budget" || pass "prose-craft em-dash budget matches SKILL.md"
grep -qF "SPECIFIC, NOT STOCK" references/prose-craft.md && pass "prose-craft: emotion rule targets stock, not naming" || fail "prose-craft emotion rule"
grep -qF "10a. **Claim no more than the evidence holds.**" references/craft-canon.md && pass "craft-canon: claim calibration" || fail "craft-canon: claim calibration"
grep -qF "## Academic papers and grant proposals" references/domains.md && pass "domains: academic section" || fail "domains: academic section"
echo "-- scanner behavior --"
if ! $PY -c "import ast,sys; ast.parse(open('scripts/scan.py').read())" 2>/dev/null; then fail "scan.py does not parse"; else
  pass "scan.py parses"
  out=$(PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py tests/fixtures/slop.md)
  for lead in "over the 2.0 budget" "trailing ', -ing'" "contrast frames" "stock phrases" "stock body clichés" "stated lesson or coda"; do
    grep -qF "$lead" <<<"$out" && pass "scan flags slop fixture: $lead" || fail "scan missed on slop fixture: $lead"
  done
  PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py tests/fixtures/slop.md --strict >/dev/null && fail "scan --strict passed the slop fixture" || pass "scan --strict fails the slop fixture"
  cout=$(PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py tests/fixtures/clean.md)
  for lead in "over the 2.0 budget" "contrast frames" "stock phrases" "stock body clichés" "stated lesson or coda"; do
    grep -qF "$lead" <<<"$cout" && fail "scan false alarm on clean fixture: $lead" || pass "scan quiet on clean fixture: $lead"
  done
  printf 'A note nobody reads isn'"'"'t memory. It'"'"'s a diary entry.\n' | PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py - | grep -qF "contrast frames" && pass "scan flags the cross-sentence contrast" || fail "scan misses the cross-sentence contrast"
  printf 'It wasn'"'"'t free. The rollout took a month.\n' | PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py - | grep -qF "it wasn't free" && pass "scan flags the setup-line candor" || fail "scan misses the setup-line candor"
  PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py tests/fixtures/clean.md --strict >/dev/null && pass "scan --strict passes the clean fixture" || fail "scan --strict failed the clean fixture"
  printf '```\nx — y — z — w\n```\nPlain words here.\n' | PYTHONDONTWRITEBYTECODE=1 $PY scripts/scan.py - | grep -qF "over the 2.0 budget" && fail "scan counts dashes inside code" || pass "scan skips code blocks"
  bad=$(grep -E '^(import|from) ' scripts/scan.py | awk '{print $2}' | cut -d. -f1 | sort -u | tr '\n' ' ')
  nonstd=$($PY -c "import sys; print(' '.join(m for m in sys.argv[1].split() if m not in sys.stdlib_module_names))" "$bad")
  [ -z "$nonstd" ] && pass "scan.py imports standard library only" || fail "scan.py imports non-stdlib: $nonstd"
fi
grep -o "—" tests/fixtures/clean.md >/dev/null && fail "clean fixture contains an em-dash" || pass "clean fixture has no em-dash"

echo "== Em-dash budget (1.0) — the rule, made countable =="
chk "punctuation budget section present" "Punctuation budget"
chk "budget stated per 1,000 words" "per 1,000 words"
chk "framed as a generation rule, not a cleanup" "generation rule"
chk "final pass counts em-dashes" "Count the em-dashes"
# DOGFOOD: SKILL.md is the always-loaded in-context exemplar — it must itself meet a low
# em-dash density, or it teaches the model the spray the rule forbids. Prose rule is <=2/1000;
# the residual here is markdown structure (headings, checklist labels, ref/changelog separators),
# so the ceiling is 10/1000 (V2.3 was ~30/1000 — full spray).
emc=$(grep -o "—" SKILL.md | wc -l | tr -d ' ')
sw=$(wc -w < SKILL.md | tr -d ' ')
dens=$(awk -v c="$emc" -v w="$sw" 'BEGIN{printf "%.1f",(w?c*1000.0/w:0)}')
ok=$(awk -v c="$emc" -v w="$sw" 'BEGIN{print ((w && c*1000.0/w<=10)?1:0)}')
if [ "$ok" -eq 1 ]; then pass "dogfood: SKILL.md em-dash density ${dens}/1000 words (<=10)"; else fail "dogfood: SKILL.md em-dash density ${dens}/1000 words (>10 — meet your own budget)"; fi
echo "  (informational) reference-file em-dash density — purge targets if high:"
for f in references/*.md; do
  ec=$(grep -o "—" "$f" | wc -l | tr -d ' '); fw=$(wc -w < "$f" | tr -d ' ')
  awk -v f="$f" -v c="$ec" -v w="$fw" 'BEGIN{printf "    %-34s %.1f /1000\n", f, (w?c*1000.0/w:0)}'
done
# purged exemplar files must stay clean (hard checks); cap 5/1000
for f in references/craft-canon.md references/banned-words.md; do
  ec=$(grep -o "—" "$f" | wc -l | tr -d ' '); fw=$(wc -w < "$f" | tr -d ' ')
  d=$(awk -v c="$ec" -v w="$fw" 'BEGIN{printf "%.1f",(w?c*1000.0/w:0)}')
  okk=$(awk -v c="$ec" -v w="$fw" 'BEGIN{print((w&&c*1000.0/w<=5)?1:0)}')
  if [ "$okk" -eq 1 ]; then pass "dogfood: $f ${d}/1000 (<=5)"; else fail "dogfood: $f ${d}/1000 (>5)"; fi
done
# dead-reference guard: nonfiction-ai-patterns.md does not exist in this skill
if grep -rqF "nonfiction-ai-patterns" SKILL.md references/; then fail "dead reference to nonfiction-ai-patterns.md present"; else pass "no dead reference to nonfiction-ai-patterns.md"; fi

echo "== Convention =="
chk "Gotchas heading" "## Gotchas"
chk "Changelog present" "## Changelog"
if have "What NOT to Do"; then fail "stale 'What NOT to Do' heading"; else pass "no 'What NOT to Do' heading"; fi
LINES=$(wc -l < SKILL.md | tr -d ' ')
[ "$LINES" -le 500 ] && pass "SKILL.md $LINES lines (<=500)" || fail "SKILL.md $LINES lines (>500)"

echo ""
echo "======================================"
echo "  PASS: $PASS    FAIL: $FAIL"
echo "======================================"
[ "$FAIL" -eq 0 ]
