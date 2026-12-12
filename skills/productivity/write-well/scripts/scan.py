#!/usr/bin/env python3
"""scan.py: count the habits write-well asks you to count, so the final pass is not a guess.

Reports leads for a human or model editor to judge, never verdicts. A hit is a place to look,
and a clean scan is not a good draft: nothing here measures voice, substance, or truth.
Standard library only.

Usage:
  python3 scan.py draft.md [--register punchy|measured] [--strict] [--json]
  cat draft.md | python3 scan.py -

--strict exits 1 when the em-dash budget is broken or a hard-ban phrase appears.
Code (fenced blocks and inline `code`) and quoted lines (starting with ">") are skipped.
"""
import argparse
import json
import re
import statistics
import sys

# Budgets from SKILL.md "Punctuation budget".
EM_CAP_PER_1000 = 2.0

# Contrast frames from edit-catalog #9. Hits are leads: an earned contrast stays.
CONTRAST = [
    r"\bnot (?:just|only|merely|simply) [^.;:!?]{1,60}?[,;:]\s*(?:but|it'?s|it is|they'?re|this is)\b",
    r"\bit'?s not (?:about )?[^.;:!?]{1,50}?[,;]\s*it'?s\b",
    r"\bisn'?t (?:just |only )?[^.;:!?]{1,50}?[,;]\s*it'?s\b",
    r"\b(?:this|that|it) (?:does not|doesn'?t) mean [^.!?]{1,60}[.!?]\s+it means\b",
    r"\bstops? being [^.;!?]{1,40} and starts? being\b",
    # the cross-sentence form: "X isn't A. It's B." (each is a lead; most earned ones survive review)
    r"\b(?:isn'?t|wasn'?t|aren'?t|weren'?t|didn'?t|doesn'?t)\b[^.!?\n]{0,60}[.!?]\s+(?:it|this|that|they)(?:'s|'re| is| was| were| are)\b[^.!?\n]{0,40}",
]

# Hard bans and stock phrases from references/banned-words.md and edit-catalog #7, #20, #22.
PHRASES = [
    "delve", "tapestry", "testament to", "beacon of", "it's worth noting", "it is worth noting",
    "at the end of the day", "in today's fast-paced", "ever-evolving", "ever-changing landscape",
    "couldn't help but", "little did", "sent shivers down", "with bated breath", "a myriad of",
    "game-changer", "game changer", "unlock your potential", "supercharge", "unleash",
    "great question", "i hope this helps", "let me know if you", "want me to",
    "here's the thing", "the hard part is", "the part that", "honestly?", "it wasn't free",
    "there was a catch", "it cost us something", "the question that matters", "the honest move",
    "lean into", "double down", "circle back", "moving forward", "deep dive",
    "pivotal moment", "seamless", "nestled", "in conclusion", "to summarize",
]
# Stock body clichés for emotion (prose-craft #4): name the feeling or earn one fresh detail.
BODY_CLICHES = [
    r"\b(?:chest|throat|stomach|jaw|heart) (?:tightened|clenched|dropped|sank|lurched|squeezed)\b",
    r"\bpit of (?:my|his|her|their) stomach\b", r"\bbreath (?:I|he|she|they) didn'?t know\b",
    r"\bheart (?:hammered|pounded|raced)\b", r"\b(?:a )?shiver ran down\b", r"\bknot in (?:my|his|her|their)\b",
]
# Lesson or coda markers, checked only in the last two paragraphs (edit-catalog #30).
LESSON = [
    r"\bthe (?:real )?(?:takeaway|lesson|point)(?: here)? is\b", r"\bbottom line\b", r"\bat its core\b",
    r"\bultimately,", r"\boverall,", r"\bin the end,", r"\bwhat (?:this|it) (?:all )?(?:means|shows) is\b",
    r"\band that'?s (?:okay|ok|the point|what matters)\b", r"\bthe answer (?:was|is) (?:never|always)\b",
]
# Participial clause after a comma (", reflecting ...", ", making ..."), heavily overused by
# instruction-tuned models relative to human writers (Reinhart et al., PNAS 2025).
PARTICIPLE = re.compile(r",\s+(?:thereby\s+|thus\s+)?[a-z]+ing\b(?!\s+(?:to|that)\b)")
NOMINAL = re.compile(r"\b[a-z]{4,}(?:tion|ment|ance|ence|ity|ization)s?\b")


def strip_code_and_quotes(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", " ", text)
    return "\n".join(l for l in text.splitlines() if not l.lstrip().startswith(">"))


def paragraphs(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    # headings, list markers and table rows are structure, not prose paragraphs
    return [p for p in paras if not re.match(r"^(#|\||[-*+] |\d+\. )", p)]


def sentences(text):
    flat = re.sub(r"\s+", " ", text)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", flat) if len(s.split()) > 0]


QUOTED = re.compile(r'"[^"\n]{1,200}"|“[^”\n]{1,200}”')


def scan(raw, register="punchy"):
    text = strip_code_and_quotes(raw)
    # Phrase checks skip text in double quotes: a change list that quotes the phrase it removed,
    # or dialogue, is not the narration using it. Dashes are still counted everywhere outside code.
    words = re.findall(r"[A-Za-z0-9'’-]+", text)
    n = max(len(words), 1)
    per_k = lambda c: round(c * 1000.0 / n, 1)
    low = QUOTED.sub(" ", text).lower().replace("’", "'")
    paras = paragraphs(text)
    sents = [s for p in paras for s in sentences(p)]
    slen = [len(s.split()) for s in sents]
    plen = [len(p.split()) for p in paras]

    em = text.count("—")
    en_as_dash = len(re.findall(r"\s–\s", text))
    double_hyphen = len(re.findall(r"\s--\s", text))
    dashes = em + en_as_dash + double_hyphen

    hits = {
        "contrast_frames": [m.group(0) for pat in CONTRAST for m in re.finditer(pat, low)],
        "stock_phrases": sorted({p for p in PHRASES if p in low}),
        "body_cliches": [m.group(0) for pat in BODY_CLICHES for m in re.finditer(pat, low)],
        "lesson_or_coda_at_end": [m.group(0) for pat in LESSON
                                  for m in re.finditer(pat, " ".join(paras[-2:]).lower())],
    }
    triads = len(re.findall(r"\b\w+,\s+\w+,?\s+and\s+\w+\b", low))
    long_cap = 30 if register == "measured" else 35
    cv = (statistics.pstdev(plen) / statistics.mean(plen)) if len(plen) >= 3 else None
    report = {
        "words": len(words),
        "dashes": {"em": em, "spaced_en": en_as_dash, "double_hyphen": double_hyphen,
                   "per_1000": per_k(dashes), "cap_per_1000": EM_CAP_PER_1000,
                   "over_budget": per_k(dashes) > EM_CAP_PER_1000},
        "sentences": {"count": len(slen),
                      "mean_words": round(statistics.mean(slen), 1) if slen else 0,
                      "stdev_words": round(statistics.pstdev(slen), 1) if len(slen) > 1 else 0,
                      f"over_{long_cap}_words": sum(1 for x in slen if x > long_cap)},
        "paragraph_length_cv": round(cv, 2) if cv is not None else None,
        "participial_clauses_per_1000": per_k(len(PARTICIPLE.findall(low))),
        "nominalizations_per_1000": per_k(len(NOMINAL.findall(low))),
        "three_item_lists_per_1000": per_k(triads),
        "numbers_per_100": round(len(re.findall(r"\b\d[\d,.%]*\b", text)) * 100.0 / n, 1),
        "hits": hits,
    }
    return report


def leads(r):
    out = []
    d = r["dashes"]
    if d["over_budget"]:
        out.append(f"dashes {d['per_1000']}/1000 words, over the {d['cap_per_1000']} budget "
                   f"(em {d['em']}, spaced en {d['spaced_en']}, ' -- ' {d['double_hyphen']}): "
                   "replace each one that is not a real interruption")
    s = r["sentences"]
    if s["count"] >= 6 and s["stdev_words"] < 4:
        out.append(f"sentence lengths barely vary (stdev {s['stdev_words']} words): rhythm reads as a monotone")
    long_key = [k for k in s if k.startswith("over_")][0]
    if s[long_key]:
        out.append(f"{s[long_key]} sentence(s) {long_key.replace('_', ' ')}: split where the reader loses the subject")
    if r["paragraph_length_cv"] is not None and r["paragraph_length_cv"] < 0.35:
        out.append(f"paragraph lengths are uniform (CV {r['paragraph_length_cv']}): let one paragraph run long and one be short")
    if r["participial_clauses_per_1000"] > 8:
        out.append(f"{r['participial_clauses_per_1000']} trailing ', -ing' clauses per 1000 words: "
                   "most claim an effect without showing it; make it a sentence or cut it")
    if r["three_item_lists_per_1000"] > 6:
        out.append(f"{r['three_item_lists_per_1000']} three-item lists per 1000 words: keep the ones with three real items")
    if r["words"] > 300 and r["numbers_per_100"] == 0:
        out.append("no numbers in 300+ words: is there a figure, date or count the brief gives you?")
    labels = {"contrast_frames": "contrast frames (keep only if B is concrete and delivered)",
              "stock_phrases": "stock phrases", "body_cliches": "stock body clichés for emotion",
              "lesson_or_coda_at_end": "a stated lesson or coda in the last two paragraphs"}
    for k, v in r["hits"].items():
        if v:
            out.append(f"{labels[k]}: " + "; ".join(sorted(set(v)))[:300])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", help="file to scan, or - for stdin")
    ap.add_argument("--register", choices=["punchy", "measured"], default="punchy")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raw = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()
    r = scan(raw, a.register)
    if a.json:
        print(json.dumps({**r, "leads": leads(r)}, indent=1))
    else:
        print(f"write-well scan: {r['words']} words | dashes {r['dashes']['per_1000']}/1000 | "
              f"sentences {r['sentences']['count']} (mean {r['sentences']['mean_words']}, "
              f"stdev {r['sentences']['stdev_words']})")
        found = leads(r)
        print("\n".join(f"- {x}" for x in found) if found else "- no leads. That says nothing about voice or truth: read it aloud.")
    if a.strict and (r["dashes"]["over_budget"] or r["hits"]["stock_phrases"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
