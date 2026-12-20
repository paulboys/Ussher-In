"""check_translator_notes_gemini.py - cross-family accuracy check of translator notes (Gemini).

Gemini reads each note against the Latin and the printed English and returns accurate / doubtful /
wrong with a one-sentence reason. It sees NO adjudication record and NO other model's output, so it
is independent of the drafting and Claude-review passes. The verdict sorts notes for human review
(doubtful and wrong first); it does not decide which notes stand.

Resumable JSONL output; failed units are retried on rerun.

Usage:
    python check_translator_notes_gemini.py --notes .../translator_notes_reviewed.jsonl \\
        --model gemini-3.1-pro-preview [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from draft_translator_notes import DEFAULT_RECONCILED, DEFAULT_SEGMENTS, START_UNIT, _read_jsonl, load_units, sha  # noqa: E402
from reconcile_ch2 import _build_adapter  # noqa: E402
from translation_adapters import _extract_json_object  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

VERDICTS = ("accurate", "doubtful", "wrong")
_PROMPT = """You are a Latin philologist checking a footnote in a facing-page edition of James \
Ussher's 'Britannicarum Ecclesiarum Antiquitates' (1639): Latin on the left, a modern English \
translation on the right. Judge ONLY whether the footnote is correct about the Latin and the English \
shown. Check: the grammar, morphology and meaning it asserts; whether the Latin words it cites are \
real forms and are glossed correctly; whether abbreviation expansions are right; whether the English \
printed actually reflects what the note says; and whether the note adds a historical or other claim \
that the Latin and English do not support.

Verdict:
- "accurate": every assertion holds.
- "doubtful": plausible, but at least one assertion is unsupported, debatable, or you cannot confirm it.
- "wrong": at least one assertion is incorrect.

Output a SINGLE valid JSON object, no markdown: {"verdict": "accurate|doubtful|wrong", "reason": "<one sentence naming the specific assertion at issue, or confirming the check>"}

LATIN:
__LATIN__

ENGLISH AS PRINTED:
__ENGLISH__

FOOTNOTE (Latin anchor: __LA__; English anchor: __EA__):
__NOTE__
"""


def build_prompt(unit: dict, rec: dict) -> str:
    return (_PROMPT.replace("__LATIN__", unit["latin"]).replace("__ENGLISH__", unit["english"])
            .replace("__LA__", rec.get("latin_anchor") or "(none)").replace("__EA__", rec.get("anchor") or "(none)")
            .replace("__NOTE__", rec.get("note") or ""))


def check_unit(adapter, unit: dict, rec: dict) -> dict:
    t0 = time.perf_counter()
    raw = adapter.complete_text(build_prompt(unit, rec))
    try:
        obj = _extract_json_object(raw)
    except Exception:  # noqa: BLE001
        return {"verdict": "error", "reason": "bad_output"}
    v = str(obj.get("verdict") or "").strip().lower()
    return {"verdict": v if v in VERDICTS else "error", "reason": str(obj.get("reason") or "").strip(),
            "latency_s": round(time.perf_counter() - t0, 3), "usage": getattr(adapter, "last_usage", None)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notes", type=Path, required=True)
    ap.add_argument("--segments", type=Path, default=DEFAULT_SEGMENTS)
    ap.add_argument("--reconciled", type=Path, default=DEFAULT_RECONCILED)
    ap.add_argument("--start-unit", default=START_UNIT, help="first segment id (default: ch2; use seg_p0032 for ch1)")
    ap.add_argument("--end-unit", default=None, help="segment ids >= this are excluded")
    ap.add_argument("--output", type=Path, default=None, help="default: <notes stem>_gemini_check.jsonl")
    ap.add_argument("--model", required=True, help="e.g. gemini-3.1-pro-preview")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    out_path = args.output or args.notes.with_name(args.notes.stem + "_gemini_check.jsonl")

    units = {u["segment_id"]: u for u in load_units(args.segments, args.reconciled, args.start_unit, args.end_unit)}
    todo = [r for r in _read_jsonl(args.notes) if r.get("status") == "ok" and r["segment_id"] in units]
    done = {}
    if out_path.exists():
        done = {r["segment_id"]: r for r in _read_jsonl(out_path)
                if r.get("verdict") in VERDICTS and r.get("note_sha256") == sha(next(
                    (x.get("note") or "" for x in todo if x["segment_id"] == r["segment_id"]), ""))}
    todo = [r for r in todo if r["segment_id"] not in done]
    print(f"notes to check: {len(todo)} (already checked: {len(done)})")
    if args.dry_run:
        if todo:
            print(build_prompt(units[todo[0]["segment_id"]], todo[0]))
        return 0

    adapter, model = _build_adapter("gemini", args.model)
    rows = list(done.values())
    n_err = 0
    for i, r in enumerate(todo, 1):
        try:
            res = check_unit(adapter, units[r["segment_id"]], r)
        except Exception as exc:  # noqa: BLE001 - recorded; rerun retries
            res = {"verdict": "error", "reason": f"{type(exc).__name__}: {str(exc)[:100]}"}
        n_err += res["verdict"] == "error"
        rows.append({"segment_id": r["segment_id"], "note_sha256": sha(r.get("note") or ""), "model": model, **res})
        out_path.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows),
                            encoding="utf-8", newline="\n")
        print(f"[{i}/{len(todo)}] {r['segment_id']}: {res['verdict']}", flush=True)
    counts = {v: sum(x["verdict"] == v for x in rows) for v in (*VERDICTS, "error")}
    print(f"\nfinished: {counts}; output {out_path}")
    return 1 if n_err else 0


if __name__ == "__main__":
    raise SystemExit(main())
