"""Phase A+ neuro-symbolic layer: structural-fidelity validators.

Deterministic post-hoc checks that catch discrete, high-consequence errors a
sentence-level scalar (COMET/CometKiwi) averages away and the glossary termbase
does not cover. Like the glossary and numeral validators, this layer only ever
emits EDITOR FLAGS — never silent rewrites — over a translated segments JSONL.

Checks
------
GREEK_DROPPED   The Latin segment quotes Greek (Ussher embeds patristic and
                classical Greek throughout), but the English rendering contains
                no Greek at all — the quotation was dropped or silently
                transliterated. The project policy is to PRESERVE the Greek
                (with a gloss), so a total loss is a fidelity error a reader
                cannot catch without the source. (severity: high)
QUOTE_OPEN_DROPPED / QUOTE_CLOSE_DROPPED
                The English has fewer opening / closing double quotation marks
                than the Latin (a quotation mark printed in the source was lost,
                e.g. by a reconcile step "balancing" a quotation that opens or
                closes in another sentence). English-only quotes (titles,
                glosses) are NOT flagged. (severity: high)
BRACKET_DROPPED Latin square brackets (editorial insertions) missing in English.
QUOTE_SPAN_DIVERGES  Walking sentences in reading order, whether we are inside a
                quotation at a sentence's end differs between Latin and English.
PAREN_CHANGED   Fewer parentheses in English (informational; often legitimate).
GREEK_THINNED   The English keeps *some* Greek but markedly less than the Latin
                (< half the Greek word count), a partial drop worth a look.
                (severity: medium)

Output schema parallels glossary_validate.py / numeral_validate.py:

    {"segment_id": "...", "page_id": "...", "flag": "GREEK_DROPPED",
     "severity": "high", "latin_greek": ["μὴ", "νήσους"], "english_greek": [],
     "latin": "...excerpt...", "english": "...excerpt...", "note": "..."}

Usage
-----
    python structural_validate.py \\
        --segments 03_segmented_text/part1/segments_sentences_xpage_opus48.jsonl \\
        --output   08_working_scratch/phase3b/structural_flags.jsonl \\
        [--start-page 46 --end-page 68]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

_DEFAULT_SEGMENTS = Path("03_segmented_text/part1/segments_with_translations.jsonl")
_DEFAULT_OUTPUT = Path("08_working_scratch/phase3b/structural_flags.jsonl")

_SEVERITY = {
    "GREEK_DROPPED": "high",
    "GREEK_THINNED": "medium",
    "QUOTE_OPEN_DROPPED": "high",
    "QUOTE_CLOSE_DROPPED": "high",
    "BRACKET_DROPPED": "high",
    "QUOTE_SPAN_DIVERGES": "medium",
    "PAREN_CHANGED": "low",
}

# Polytonic + monotonic Greek letter ranges: basic Greek block (U+0370–03FF,
# which holds the core alphabet α–ω) + Greek Extended (U+1F00–1FFF, accented
# polytonic forms). Written as explicit \u escapes — a literal range like the
# characters for U+0370..U+037F silently misses the alphabet (U+0391–03C9).
_GREEK_CHAR = "[\u0370-\u03FF\u1F00-\u1FFF]"
# A Greek "word" is a run of >= 2 Greek letters (single stray glyphs are OCR
# noise or accent artifacts, not a quotation).
_GREEK_WORD_RE = re.compile(_GREEK_CHAR + r"{2,}")

# Caret sentinels ('^b') mark footnote anchors; strip so they never split a run.
_CARET_RE = re.compile(r"\^[A-Za-z0-9]{1,2}")


def _strip_carets(text: str) -> str:
    return _CARET_RE.sub("", text or "")


def _greek_words(text: str) -> list[str]:
    return _GREEK_WORD_RE.findall(_strip_carets(text or ""))


def english_for(record: dict) -> str:
    """Latest translation text: translation_history[-1].english, else final_english."""
    history = record.get("translation_history") or []
    if history:
        text = (history[-1] or {}).get("english") or ""
        if text.strip():
            return text
    return record.get("final_english") or ""


def _page_num(record: dict) -> int | None:
    pid = str(record.get("page_id") or "")
    m = re.search(r"(\d+)", pid) or re.search(r"_p(\d+)_", str(record.get("segment_id") or ""))
    return int(m.group(1)) if m else None


def _order_key(record: dict) -> int:
    seq = record.get("seq")
    if isinstance(seq, int):
        return seq
    m = re.search(r"(\d+)\D*$", str(record.get("segment_id") or ""))
    return int(m.group(1)) if m else 0


def _excerpt(text: str, limit: int = 160) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit] + "…"


_OPEN_CTX = re.compile(r"(^|[\s(\[—–‘“])\"")


def quote_marks(text: str) -> tuple[int, int]:
    """(opening, closing) double quotation marks. Straight quotes are classified by
    context (open after start/space/bracket/dash, else close); curly ones as typed."""
    t = _strip_carets(text or "")
    opens = t.count("“")
    closes = t.count("”")
    straight = _OPEN_CTX.sub(lambda m: m.group(1) + "“", t)
    opens += straight.count("“") - t.count("“")
    closes += straight.count('"')
    return opens, closes


def validate_quotes(segments_path: Path, *, start_page: int | None,
                    end_page: int | None) -> list[dict]:
    """Quote / bracket fidelity over body sentences in file (reading) order."""
    flags: list[dict] = []
    la_depth = en_depth = 0
    for raw in segments_path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        rec = json.loads(raw)
        seg_id = str(rec.get("segment_id") or "")
        if "_fn_" in seg_id or rec.get("segment_type") == "footnote":
            continue
        pn = _page_num(rec)
        if (start_page is not None and (pn is None or pn < start_page)) or            (end_page is not None and (pn is None or pn > end_page)):
            continue
        latin = str(rec.get("latin_text") or "")
        english = english_for(rec)
        if not latin.strip() or not english.strip():
            continue
        lo, lc = quote_marks(latin)
        eo, ec = quote_marks(english)
        la_depth = max(0, la_depth + lo - lc)
        en_depth = max(0, en_depth + eo - ec)

        def add(flag: str, note: str) -> None:
            flags.append({
                "segment_id": seg_id, "page_id": rec.get("page_id", ""), "flag": flag,
                "severity": _SEVERITY[flag], "latin_quotes": [lo, lc], "english_quotes": [eo, ec],
                "latin": _excerpt(latin), "english": _excerpt(english), "note": note,
            })

        if eo < lo:
            add("QUOTE_OPEN_DROPPED", f"Latin has {lo} opening quotation mark(s); English {eo}.")
        if ec < lc:
            add("QUOTE_CLOSE_DROPPED", f"Latin has {lc} closing quotation mark(s); English {ec}.")
        if latin.count("[") > english.count("["):
            add("BRACKET_DROPPED", f"Latin has {latin.count('[')} '[' ; English {english.count('[')}.")
        if latin.count("(") > english.count("("):
            add("PAREN_CHANGED", f"Latin has {latin.count('(')} '(' ; English {english.count('(')}.")
        if (la_depth > 0) != (en_depth > 0) and eo >= lo and ec >= lc:
            add("QUOTE_SPAN_DIVERGES",
                f"At this sentence's end the Latin is {'inside' if la_depth else 'outside'} a "
                f"quotation, the English {'inside' if en_depth else 'outside'}.")
            en_depth = la_depth      # resync so one divergence is reported once
    return flags


def validate(segments_path: Path, *,
             start_page: int | None, end_page: int | None,
             window: int = 1) -> list[dict]:
    """Scan a translated segments JSONL for structural-fidelity failures.

    Greek presence is checked against the segment's English plus ``window``
    neighbours on the same page and kind (body/footnote), because a quoted
    Greek phrase and its gloss may land on the adjacent line under line-keyed
    segmentation — the same windowing the glossary and numeral validators use.
    """
    segs: list[dict] = []
    for raw in segments_path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw:
            continue
        rec = json.loads(raw)
        pn = _page_num(rec)
        if start_page is not None and (pn is None or pn < start_page):
            continue
        if end_page is not None and (pn is None or pn > end_page):
            continue
        latin = str(rec.get("latin_text") or "").strip()
        if not latin:
            continue
        seg_id = str(rec.get("segment_id") or "")
        segs.append({
            "seg_id": seg_id, "page_id": rec.get("page_id", ""), "page_num": pn,
            "kind": "fn" if "_fn_" in seg_id else "body",
            "order": _order_key(rec), "latin": latin,
            "english": english_for(rec).strip(),
        })

    groups: dict[tuple, list[dict]] = {}
    for s in segs:
        groups.setdefault((s["page_num"], s["kind"]), []).append(s)
    for g in groups.values():
        g.sort(key=lambda s: s["order"])
    pos: dict[str, tuple] = {
        s["seg_id"]: (key, i) for key, g in groups.items() for i, s in enumerate(g)
    }

    def window_english(seg: dict) -> str:
        key, i = pos[seg["seg_id"]]
        g = groups[key]
        lo, hi = max(0, i - window), min(len(g), i + window + 1)
        return " ".join(g[j]["english"] for j in range(lo, hi))

    flags: list[dict] = []
    for seg in segs:
        latin_greek = _greek_words(seg["latin"])
        if not latin_greek:
            continue  # no Greek quoted in the source
        english_greek = _greek_words(window_english(seg))

        if not english_greek:
            flags.append({
                "segment_id": seg["seg_id"], "page_id": seg["page_id"],
                "flag": "GREEK_DROPPED", "severity": _SEVERITY["GREEK_DROPPED"],
                "latin_greek": latin_greek[:12], "english_greek": [],
                "latin": _excerpt(seg["latin"]),
                "english": _excerpt(seg["english"]) or "(empty)",
                "note": f"Source quotes {len(latin_greek)} Greek word(s); the "
                        "English keeps none. Confirm the Greek was preserved "
                        "(project policy) rather than dropped or transliterated.",
            })
        elif len(english_greek) * 2 < len(latin_greek):
            flags.append({
                "segment_id": seg["seg_id"], "page_id": seg["page_id"],
                "flag": "GREEK_THINNED", "severity": _SEVERITY["GREEK_THINNED"],
                "latin_greek": latin_greek[:12], "english_greek": english_greek[:12],
                "latin": _excerpt(seg["latin"]),
                "english": _excerpt(seg["english"]) or "(empty)",
                "note": f"Source quotes {len(latin_greek)} Greek word(s); the "
                        f"English keeps only {len(english_greek)}. Possible "
                        "partial drop — confirm the quotation is complete.",
            })
    return flags


def main() -> int:
    p = argparse.ArgumentParser(description="Structural-fidelity validator (Greek preservation).")
    p.add_argument("--segments", type=Path, default=_DEFAULT_SEGMENTS)
    p.add_argument("--output", type=Path, default=_DEFAULT_OUTPUT)
    p.add_argument("--start-page", type=int, default=None)
    p.add_argument("--end-page", type=int, default=None)
    p.add_argument("--window", type=int, default=1,
                   help="Neighbour lines each side to include when checking the "
                        "English for the source's Greek (suppresses line-break "
                        "false positives). 0 = strict line-exact. Default 1.")
    args = p.parse_args()

    if not args.segments.exists():
        print(f"segments file not found: {args.segments}", file=sys.stderr)
        return 2

    flags = validate(args.segments,
                     start_page=args.start_page, end_page=args.end_page,
                     window=args.window)
    flags += validate_quotes(args.segments, start_page=args.start_page, end_page=args.end_page)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as h:
        for f in flags:
            h.write(json.dumps(f, ensure_ascii=False) + "\n")

    by_flag: dict[str, int] = {}
    for f in flags:
        by_flag[f["flag"]] = by_flag.get(f["flag"], 0) + 1
    rng = ""
    if args.start_page is not None or args.end_page is not None:
        rng = f" (pages {args.start_page}-{args.end_page})"
    print(f"Scanned {args.segments}")
    print(f"Wrote {len(flags)} flag(s) to {args.output}{rng}")
    for flag in _SEVERITY:
        if by_flag.get(flag):
            print(f"  {flag:16s} {by_flag[flag]:4d}  [{_SEVERITY[flag]}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
