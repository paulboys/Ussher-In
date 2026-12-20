"""Restore double quotation marks / square brackets the English lost (plan step 2).

Targets only sentences where structural_validate.quote_marks shows the English has fewer
opening/closing double quotes (or square brackets) than the Latin. Sonnet, several
sentences per call, is asked to INSERT the missing marks and change nothing else. A reply
is accepted only if, with all quote/bracket characters removed, the English equals the
current English (whitespace-normalised) and the Latin's marks are now all present.
Accepted text is appended as a new translation_history entry, stage ``quote_restore``.
Failures are left untouched and listed; rerun retries them.

Usage:
    python restore_quotes.py --segments-name segments_sentences_xpage.jsonl --range 32 45 --dry-run
    python restore_quotes.py --segments-name ..._slim.jsonl --range 46 68 \
        --mirror segments_sentences_xpage_reconciled.jsonl
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SEG_DIR = HERE.parents[1] / "03_segmented_text"

from structural_validate import english_for, quote_marks  # noqa: E402

DEFAULT_MODEL = "claude-sonnet-5-5"
BATCH = 6
MARKS = re.compile("[\"“”\\[\\]]")

PROMPT = """You are restoring punctuation that was lost from English translations of Latin
sentences. Each item gives the Latin (with its quotation marks and brackets), the current
English, and which marks are missing from the English. A quotation may open in one sentence
and close in another, so a sentence can legitimately contain only an opening or only a
closing quotation mark.

For each item, insert ONLY the missing marks into the English, at the point that corresponds
to the same mark in the Latin: a straight double quote for each missing quotation mark
(opening before the first word of the quoted text; closing right after its last word and
any closing punctuation, as the English has it), and [ ] for missing brackets. Do NOT
change, add or remove any other character (no rewording, no punctuation or capitalisation
changes; keep ^x footnote markers exactly as they are).

Return JSON only: [{"id": "...", "english": "<English with the marks inserted>"}, ...], one
entry per item.

ITEMS:
"""


def norm(s: str) -> str:
    return " ".join((s or "").split())


def missing_marks(latin: str, english: str) -> list[str]:
    lo, lc = quote_marks(latin)
    eo, ec = quote_marks(english)
    out = []
    if eo < lo:
        out.append(f"{lo - eo} opening quotation mark(s)")
    if ec < lc:
        out.append(f"{lc - ec} closing quotation mark(s)")
    if latin.count("[") > english.count("["):
        out.append("square bracket(s) [ ]")
    return out


def validate_reply(new: str, old: str, latin: str) -> str | None:
    if norm(MARKS.sub("", new)) != norm(MARKS.sub("", old)):
        return "English text changed"
    if missing_marks(latin, new):
        return "marks still missing: " + ", ".join(missing_marks(latin, new))
    no, nc = quote_marks(new)
    oo, oc = quote_marks(old)
    if no < oo or nc < oc:
        return "an existing quotation mark was removed"
    return None


def read(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def write(path: Path, recs: list[dict]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs), encoding="utf-8")
    tmp.replace(path)


def append_history(rec: dict, english: str, model: str, now: str) -> None:
    hist = rec.setdefault("translation_history", [])
    hist.append({"version": (hist[-1].get("version", 0) + 1) if hist else 1,
                 "stage": "quote_restore", "timestamp": now, "english": english, "model": model})


CARET = re.compile(r"\^[A-Za-z0-9]{1,2}")


def sync_mirror(recs: list[dict], mirror: list[dict], model: str, now: str) -> list[str]:
    """Copy each ``quote_restore`` entry into the mirror file (e.g. the reconciled file
    that the marker-bearing slim file was derived from). The mirror carries no footnote
    carets, so compare and write with carets stripped. Idempotent. Returns problems."""
    by_id = {r["segment_id"]: r for r in mirror}
    problems = []
    for r in recs:
        hist = r.get("translation_history") or []
        if len(hist) < 2 or hist[-1].get("stage") != "quote_restore":
            continue
        m = by_id.get(r["segment_id"])
        if m is None:
            continue
        new = CARET.sub("", hist[-1]["english"])
        cur = english_for(m)
        if cur == new:
            continue                                     # already synced
        if norm(CARET.sub("", cur)) != norm(CARET.sub("", hist[-2].get("english", ""))):
            problems.append(f"{r['segment_id']}: mirror file's English differs; mirror not updated")
            continue
        append_history(m, new, model, now)
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--part", default="part1")
    ap.add_argument("--segments-name", required=True)
    ap.add_argument("--range", nargs=2, type=int, required=True, metavar=("FIRST", "LAST"))
    ap.add_argument("--mirror", default=None, help="second segments file to receive the same entries")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--batch", type=int, default=BATCH)
    ap.add_argument("--timeout-seconds", type=float, default=300.0)
    args = ap.parse_args(argv)

    path = SEG_DIR / args.part / args.segments_name
    recs = read(path)
    first, last = args.range
    todo = []
    for r in recs:
        if r.get("segment_type") == "footnote":
            continue
        m = re.search(r"(\d+)", r.get("page_id") or "")
        if not m or not first <= int(m.group(1)) <= last:
            continue
        en, la = english_for(r), r.get("latin_text") or ""
        miss = missing_marks(la, en)
        if miss and en.strip():
            todo.append((r, la, en, miss))
    print(f"{path.name} pages {first}-{last}: {len(todo)} sentence(s) missing marks")
    for r, _, _, miss in todo:
        print(f"  {r['segment_id']}: {'; '.join(miss)}")
    if args.dry_run or not todo:
        return 0

    from provider_config import default_config
    from translation_adapters import AnthropicTranslationAdapter
    from place_markers import SLIM_CLI_ARGS
    adapter = AnthropicTranslationAdapter(replace(default_config().translation_provider(),
                                                  model=args.model, timeout_seconds=args.timeout_seconds))
    adapter.extra_cli_args = SLIM_CLI_ARGS
    usage_log = path.with_name(path.name + ".restore_quotes_usage.jsonl")
    mirror = read(SEG_DIR / args.part / args.mirror) if args.mirror else None
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    failed, cost = [], 0.0
    for b in range(0, len(todo), args.batch):
        batch = todo[b:b + args.batch]
        items = [{"id": r["segment_id"], "latin": la, "english": en, "missing": miss}
                 for r, la, en, miss in batch]
        try:
            raw, usage = adapter.complete_text_with_usage(
                PROMPT + json.dumps(items, ensure_ascii=False, indent=1))
            t = raw.strip()
            t = t[t.find("["): t.rfind("]") + 1]
            replies = {str(d["id"]): str(d["english"]) for d in json.loads(t)}
        except Exception as exc:    # noqa: BLE001 - logged; items stay for rerun
            usage, replies = {"error": f"{exc.__class__.__name__}: {str(exc)[:200]}"}, {}
        ok = 0
        for r, la, en, _ in batch:
            got = replies.get(r["segment_id"])
            why = "no reply" if got is None else validate_reply(got.strip(), en, la)
            if why:
                failed.append(f"{r['segment_id']}: {why}")
                continue
            append_history(r, got.strip(), args.model, now)
            ok += 1
        write(path, recs)
        cost += float(usage.get("total_cost_usd") or 0.0)
        with usage_log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"at": now, "model": args.model, "accepted": ok,
                                 "segments": [i["id"] for i in items], **usage}, ensure_ascii=False) + "\n")
        print(f"  batch {b // args.batch + 1}: {ok}/{len(batch)} accepted", flush=True)
    if mirror is not None:
        for line in sync_mirror(recs, mirror, args.model, now):
            failed.append(line)
        write(SEG_DIR / args.part / args.mirror, mirror)
    print(f"Sonnet cost reported by CLI: ${cost:.4f}  (log: {usage_log.name})")
    if failed:
        print("NOT RESTORED (left untouched):")
        for f in failed:
            print("  " + f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
