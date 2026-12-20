"""Carry the 1847 print layout into the sentence data (plan step 3).

Input: per-line ``layout`` tags in the Phase 3b annotations (capture_layout.py,
confirmed in the annotator) and a sentence segments file. Output: a sidecar
``03_segmented_text/<part>/layout_markup.jsonl``; the segments file is not edited.

Layout tokens mark the START of print lines that matter for typesetting:

    ⟦¶⟧  new indented paragraph          ⟦p⟧  prose resumes flush after a block
    ⟦v⟧  verse line                      ⟦v+⟧ verse line set further in
    ⟦q⟧  block quotation begins          ⟦h⟧  heading line
    ⟦a⟧  chapter argument begins

Line-start tokens (not open/close pairs) because the segmenter splits sentences at
``.``/``;`` inside verse: a verse block often spans several sentence records.

Latin is marked deterministically from each sentence's source_line_ids. English:
a token at the very start of a sentence goes at the start of its English (no model);
tokens that fall mid-sentence are placed by Sonnet, several sentences per call. A
reply is accepted only if, with tokens removed, the English is unchanged and the
token sequence equals the Latin's. Each sidecar record stores the exact Latin and
English it was computed from; the exporter ignores a record whose source text no
longer matches (stale) and reports it.

Usage:
    python apply_layout.py --segments-name segments_sentences_xpage.jsonl --range 32 45 --dry-run
    python apply_layout.py --segments-name ..._slim.jsonl --range 46 68 [--confirmed-only]
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import time
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

ANN_DIR = ROOT / "08_working_scratch" / "phase3b" / "annotations"
SEG_DIR = ROOT / "03_segmented_text"

CARET = re.compile(r"\^([A-Za-z0-9]{1,2})")
TOKEN = re.compile(r"⟦(?:¶|p|v\+?|q|h|a)⟧")
DEFAULT_MODEL = "claude-sonnet-5-5"
BATCH = 6


# ---------------------------------------------------------------------------
# Line tokens from layout tags
# ---------------------------------------------------------------------------

def load_lines(page_ids: list[str]) -> list[dict]:
    """All body lines of the pages, in reading order, with their layout (may be None)."""
    out = []
    for pid in page_ids:
        f = ANN_DIR / f"page_{pid}.json"
        if not f.exists():
            continue
        body = json.loads(f.read_text(encoding="utf-8")).get("regions", {}).get("body", [])
        out.extend(sorted(body, key=lambda l: l.get("seq") or 0))
    return out


def line_tokens(lines: list[dict]) -> dict[str, str]:
    """line_id -> token for lines that start something; prose continuation lines get none."""
    toks: dict[str, str] = {}
    blocks = [(l.get("layout") or {}).get("block", "prose") for l in lines]
    for i, l in enumerate(lines):
        lay = l.get("layout") or {}
        block = blocks[i]
        prev = blocks[i - 1] if i > 0 else "prose"
        if block == "verse":
            j = i
            while j > 0 and blocks[j - 1] == "verse":
                j -= 1
            k = i
            while k + 1 < len(lines) and blocks[k + 1] == "verse":
                k += 1
            rank = {"none": 0, "small": 1, "large": 2}
            ranks = [rank.get((lines[x].get("layout") or {}).get("indent_left", "none"), 0)
                     for x in range(j, k + 1)]
            further = rank.get(lay.get("indent_left", "none"), 0) > min(ranks)
            toks[l["line_id"]] = "⟦v+⟧" if further else "⟦v⟧"
        elif block == "heading":
            toks[l["line_id"]] = "⟦h⟧"
        elif block in ("argument", "block_quote"):
            if prev != block or lay.get("para_start"):
                toks[l["line_id"]] = "⟦a⟧" if block == "argument" else "⟦q⟧"
        else:  # prose
            if lay.get("para_start"):
                toks[l["line_id"]] = "⟦¶⟧"
            elif prev != "prose":
                toks[l["line_id"]] = "⟦p⟧"
    return toks


# ---------------------------------------------------------------------------
# Latin: find each source line's start in latin_text
# ---------------------------------------------------------------------------

def rebuilt_join(texts: list[str]) -> tuple[str, list[int]]:
    """sentence_segment._build_sentence_unit's join (de-hyphenate, else one space)."""
    chunks, starts, pos, prev_h = [], [], 0, False
    for i, t in enumerate(texts):
        t = t.strip()
        hyph = t.endswith("-") and i < len(texts) - 1
        body = t[:-1] if hyph else t
        if i > 0 and not prev_h:
            chunks.append(" ")
            pos += 1
        starts.append(pos)
        chunks.append(body)
        pos += len(body)
        prev_h = hyph
    return "".join(chunks), starts


def strip_with_map(text: str) -> tuple[str, list[int]]:
    """Remove ^x carets; return (stripped, idx) with idx[k] = index in *text* of stripped char k
    (plus a final entry for end-of-string)."""
    out, idx, i = [], [], 0
    while i < len(text):
        m = CARET.match(text, i)
        if m:
            i = m.end()
            continue
        out.append(text[i])
        idx.append(i)
        i += 1
    idx.append(len(text))
    return "".join(out), idx


def line_offsets(latin: str, line_texts: list[str]) -> tuple[list[int], bool]:
    """Offsets in *latin* (with carets) where each source line starts.
    Returns (offsets, exact): exact=False when the stored Latin differs from the gold
    lines (later emendation) and offsets were mapped through a diff alignment."""
    joined, starts = rebuilt_join([CARET.sub("", t) for t in line_texts])
    stripped, idx = strip_with_map(latin)
    if joined == stripped:
        return [idx[s] for s in starts], True
    sm = difflib.SequenceMatcher(None, joined, stripped, autojunk=False)
    mapped = []
    for s in starts:
        tgt = None
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if i1 <= s < i2 or (s == i2 == len(joined)):
                tgt = j1 + (s - i1) if tag == "equal" else j1
                break
        mapped.append(idx[min(tgt if tgt is not None else len(stripped), len(stripped))])
    return mapped, False


def mark_latin(latin: str, offsets: list[int], tokens: list[str]) -> str:
    out = latin
    for off, tok in sorted(zip(offsets, tokens), key=lambda x: -x[0]):
        if tok:
            out = out[:off] + tok + out[off:]
    return out


def token_seq(text: str) -> list[str]:
    return TOKEN.findall(text or "")


# ---------------------------------------------------------------------------
# English: deterministic when all tokens are sentence-initial, else Sonnet
# ---------------------------------------------------------------------------

def leading_only(latin_marked: str) -> bool:
    """True when every token sits at the very start of the sentence (before any text)."""
    rest = latin_marked
    while True:
        m = TOKEN.match(rest)
        if not m:
            break
        rest = rest[m.end():]
    return not TOKEN.search(rest)


PROMPT = """You are adding layout tokens to English translations of Latin sentences from a
17th-century book, so that a facing-page edition can reproduce the printed layout.

Each Latin sentence carries tokens at the start of printed lines:
  ⟦v⟧ / ⟦v+⟧  start of a verse line (⟦v+⟧ = verse line set further in)
  ⟦¶⟧ new paragraph   ⟦p⟧ prose resumes after a verse/quote block
  ⟦q⟧ block quotation begins   ⟦h⟧ heading line   ⟦a⟧ chapter argument begins

For each item, insert into the English exactly the same tokens, in the same order, each
at the point where the English for that Latin line begins. For verse, break the English
so each ⟦v⟧ begins the English of the corresponding Latin verse line as nearly as the
sense allows. Break only at phrase or clause boundaries: every English verse line must
read as a sensible phrase. Never leave a line of one or two words (e.g. "After he" /
"had governed..."); when Latin word order cannot be followed, move the break to the
nearest clause boundary instead. Do NOT change, add or remove any other character of
the English (no rewording, no punctuation or capitalisation changes, keep ^x footnote
markers as they are). Put each token directly before a word, or before an opening
quotation mark that starts the line, with a space before it where the English has one.

Return JSON only: [{"id": "...", "english": "<English with tokens>"}, ...] with one
entry per item.

ITEMS:
"""


def build_prompt(items: list[dict]) -> str:
    return PROMPT + json.dumps(
        [{"id": it["segment_id"], "latin": it["latin_marked"], "english": it["english_source"]}
         for it in items], ensure_ascii=False, indent=1)


def norm(s: str) -> str:
    return " ".join((s or "").split())


def validate_english(marked: str, source: str, latin_marked: str) -> str | None:
    """Accept only if tokens-stripped English == source (modulo whitespace) and the
    token sequence equals the Latin's. Returns the reason on failure, else None."""
    if token_seq(marked) != token_seq(latin_marked):
        return f"token sequence {token_seq(marked)} != Latin {token_seq(latin_marked)}"
    if norm(TOKEN.sub("", marked)) != norm(source):
        return "English text changed"
    return None


OPEN_QUOTE_BEFORE_TOKENS = re.compile(r"([\"“‘'])((?:⟦(?:¶|p|v\+?|q|h|a)⟧)+)")


def tokens_outside_quotes(text: str) -> str:
    """'"⟦v⟧Who' -> '⟦v⟧"Who': an opening quote belongs to the line the token starts.
    Token-stripped text is unchanged, so validation still holds."""
    return OPEN_QUOTE_BEFORE_TOKENS.sub(lambda m: m.group(2) + m.group(1), text)


def review_flags(english_marked: str) -> list[str]:
    """Heuristic flags for a human look (not rejections): very short English verse lines,
    and a token placed just inside an opening quotation mark."""
    flags = []
    parts = TOKEN.split(english_marked)
    toks = TOKEN.findall(english_marked)
    for tok, txt, nxt in zip(toks, parts[1:], toks[1:] + [None]):
        if tok.startswith("⟦v") and nxt and nxt.startswith("⟦v") and len(txt.split()) <= 2:
            flags.append(f"short verse line: {txt.strip()!r}")
    if re.search(r"(?:^|\s)[\"“‘']⟦", english_marked):
        flags.append("token inside an opening quotation mark")
    return flags


def parse_batch_reply(raw: str) -> dict[str, str]:
    t = (raw or "").strip()
    if t.startswith("```"):
        t = t.strip("`").removeprefix("json").strip()
    data = json.loads(t[t.find("["): t.rfind("]") + 1])
    return {str(d.get("id")): str(d.get("english", "")) for d in data if isinstance(d, dict)}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def load_sidecar(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_sidecar(path: Path, recs: list[dict]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs), encoding="utf-8")
    tmp.replace(path)


def latest_english(seg: dict) -> str:
    hist = seg.get("translation_history") or []
    t = (hist[-1] or {}).get("english") if hist else ""
    return t if isinstance(t, str) else ""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--part", default="part1")
    ap.add_argument("--segments-name", required=True)
    ap.add_argument("--range", nargs=2, type=int, required=True, metavar=("FIRST", "LAST"))
    ap.add_argument("--confirmed-only", action="store_true",
                    help="use only lines whose layout_status is confirmed")
    ap.add_argument("--dry-run", action="store_true", help="report; no model calls, no writes")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--batch", type=int, default=BATCH)
    ap.add_argument("--timeout-seconds", type=float, default=300.0)
    ap.add_argument("--redo", nargs="*", default=[], metavar="SEGMENT_ID",
                    help="drop these sentences' sidecar records and mark them again")
    args = ap.parse_args(argv)

    first, last = args.range
    page_ids = [f"p{n:04d}" for n in range(first - 1, last + 2)]   # neighbours for context
    lines = load_lines(page_ids)
    if args.confirmed_only:
        for l in lines:
            if l.get("layout_status") != "confirmed":
                l.pop("layout", None)
    by_id = {l["line_id"]: l for l in lines}
    toks = line_tokens(lines)
    statuses = {l["line_id"]: l.get("layout_status") for l in lines}

    seg_path = SEG_DIR / args.part / args.segments_name
    segs = [json.loads(l) for l in seg_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    sidecar_path = SEG_DIR / args.part / "layout_markup.jsonl"
    sidecar = load_sidecar(sidecar_path)
    for r in sidecar:                       # idempotent normalisation of older records
        r["english_marked"] = tokens_outside_quotes(r["english_marked"])
        if r.get("english_method") == "sonnet":
            r["review_flags"] = review_flags(r["english_marked"])
    if args.redo and not args.dry_run:
        sidecar = [r for r in sidecar if r["segment_id"] not in set(args.redo)]
        write_sidecar(sidecar_path, sidecar)
    have = {(r["segment_id"], r["latin_marked"], r["english_source"]): r for r in sidecar}

    def in_range(s):
        m = re.search(r"(\d+)", s.get("page_id") or "")
        return m and first <= int(m.group(1)) <= last

    todo_det, todo_llm, approx, no_layout = [], [], [], 0
    for s in segs:
        if s.get("segment_type") == "footnote" or not in_range(s):
            continue
        ids = s.get("source_line_ids") or []
        if any((by_id.get(i) or {}).get("layout") is None for i in ids):
            no_layout += 1
        stoks = [toks.get(i, "") for i in ids]
        if not any(stoks):
            continue
        latin = s.get("latin_text") or ""
        texts = [(by_id.get(i) or {}).get("text_gold", "") for i in ids]
        offs, exact = line_offsets(latin, texts)
        if not exact:
            approx.append(s["segment_id"])
        lm = mark_latin(latin, offs, stoks)
        en = latest_english(s)
        st = "confirmed" if all(statuses.get(i) == "confirmed" for i in ids if toks.get(i)) else "proposed"
        item = {"segment_id": s["segment_id"], "latin_source": latin, "latin_marked": lm,
                "english_source": en, "layout_status": st, "latin_exact": exact}
        if (s["segment_id"], lm, en) in have:
            continue
        (todo_det if leading_only(lm) else todo_llm).append(item)

    print(f"segments file: {seg_path.name}  pages {first}-{last}")
    print(f"  sentences needing markup: {len(todo_det) + len(todo_llm)} new "
          f"({len(todo_det)} sentence-initial only, {len(todo_llm)} need Sonnet); "
          f"{len(have)} already in sidecar")
    if no_layout:
        print(f"  WARN: {no_layout} sentence(s) include lines with no layout tag")
    if approx:
        print(f"  NOTE: Latin differs from gold lines (emended); offsets diff-aligned: {', '.join(approx)}")
    if args.dry_run:
        for it in todo_llm:
            print(f"    LLM  {it['segment_id']}: {it['latin_marked'][:140]}")
        return 0

    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    for it in todo_det:
        lead = "".join(token_seq(it["latin_marked"]))
        sidecar.append({**it, "english_marked": lead + it["english_source"],
                        "english_method": "sentence-initial", "at": now})
    write_sidecar(sidecar_path, sidecar)

    if not todo_llm:
        print("  no Sonnet calls needed")
        return 0

    from provider_config import default_config
    from translation_adapters import AnthropicTranslationAdapter
    from place_markers import SLIM_CLI_ARGS
    provider = replace(default_config().translation_provider(), model=args.model,
                       timeout_seconds=args.timeout_seconds)
    adapter = AnthropicTranslationAdapter(provider)
    adapter.extra_cli_args = SLIM_CLI_ARGS
    usage_log = sidecar_path.with_name("layout_markup_usage.jsonl")
    cost, failed = 0.0, []
    for b in range(0, len(todo_llm), args.batch):
        batch = todo_llm[b:b + args.batch]
        try:
            raw, usage = adapter.complete_text_with_usage(build_prompt(batch))
            replies = parse_batch_reply(raw)
        except Exception as exc:     # noqa: BLE001 - logged, items left for rerun
            raw, usage, replies = "", {"error": f"{exc.__class__.__name__}: {str(exc)[:200]}"}, {}
        ok = 0
        for it in batch:
            got = replies.get(it["segment_id"])
            why = "no reply" if got is None else validate_english(got, it["english_source"], it["latin_marked"])
            if why:
                failed.append(f"{it['segment_id']}: {why}")
                continue
            got = tokens_outside_quotes(got)
            flags = review_flags(got)
            sidecar.append({**it, "english_marked": got.strip(), "english_method": "sonnet",
                            "model": args.model, "at": now, "review_flags": flags})
            for f in flags:
                print(f"    REVIEW {it['segment_id']}: {f}")
            ok += 1
        write_sidecar(sidecar_path, sidecar)      # checkpoint per batch
        cost += float(usage.get("total_cost_usd") or 0.0)
        with usage_log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"at": now, "model": args.model, "segments": [i["segment_id"] for i in batch],
                                 "accepted": ok, **usage}, ensure_ascii=False) + "\n")
        print(f"  batch {b // args.batch + 1}: {ok}/{len(batch)} accepted", flush=True)

    print(f"  Sonnet cost reported by CLI: ${cost:.4f}  (log: {usage_log.name})")
    if failed:
        print("  FAILED (left out of the sidecar; rerun retries):")
        for f in failed:
            print(f"    {f}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
