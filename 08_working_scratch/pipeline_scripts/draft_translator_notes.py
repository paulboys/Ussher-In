"""draft_translator_notes.py - reader-facing philological notes for a reconciled chapter.

The adjudication pass (``reconcile_ch2.py``) leaves editor-facing notes (``decision``,
``issue_rulings``) that refer to blind candidate letters and cannot be printed. This pass turns
that record into at most one short, reader-facing note per unit, for the facing-page edition.

What the model sees per unit: the Latin, the English AS PRINTED (marker carets stripped), the
adjudication ``decision`` and the accept/reject rulings (claim span + reason), and any
``manual_correction``. It does NOT see the competing translations, Baker, or model names, and
the prompt forbids mentioning them (``lint_translator_notes.py`` enforces this afterwards).

Each output record carries ``english_sha256`` (hash of the printed English the note was written
for) so a later edit to that English invalidates the note instead of leaving it attached to
wording it was never written for.

Output is appended per unit and the run is resumable (units with a finished record are skipped;
``anchor_*`` and ``latin_anchor_*`` failures are retried on rerun).

Usage:
    python draft_translator_notes.py --model claude-opus-4-8 --dry-run --limit 3
    python draft_translator_notes.py --model claude-opus-4-8 --only seg_p0050_s0006 ...
    python draft_translator_notes.py --model claude-opus-4-8 \\
        --output 04_translation_work/ab/antiquitates_ch2/reconciled/translator_notes.jsonl
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mqm_judge import _strip_carets  # noqa: E402
from reconcile_ch2 import _build_adapter  # noqa: E402
from translation_adapters import ModelMismatchError, _extract_json_object, complete_with_usage  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
CH2 = ROOT / "04_translation_work" / "ab" / "antiquitates_ch2"
DEFAULT_SEGMENTS = ROOT / "03_segmented_text" / "part1" / "segments_sentences_xpage_reconciled_markers_slim.jsonl"
DEFAULT_RECONCILED = CH2 / "reconciled" / "reconciled_opus48.jsonl"
DEFAULT_OUTPUT = CH2 / "reconciled" / "translator_notes.jsonl"
START_UNIT = "seg_p0046"

_PROMPT = """You are writing a footnote for readers of a facing-page scholarly edition of an \
early-modern Latin work (James Ussher's 'Britannicarum Ecclesiarum Antiquitates', 1639): Latin on \
the left page, a modern English translation on the right. Below are ONE unit's Latin, the English \
as printed, and the editor's working record of how the English was decided. Decide whether a \
reader needs a note on this unit and, if so, write it.

WRITE A NOTE ONLY WHEN the English reflects a choice the Latin leaves open or hard to see: an \
ambiguous construction or case, a participle or clause attached one way rather than another, a \
technical or medieval Latin term, the form of a proper or place name, an abbreviated or doubtful \
reading, or a word for which the English is a deliberate judgement. If the English is a plain, \
uncontroversial rendering, return no note. Most units need none.

RULES:
- The LATIN is the authority. Ground every statement in the Latin wording and in the editor's \
record below. Add no new interpretation, historical claim or source that the record does not support.
- Explain by philological principle (grammar, syntax, lexicon, orthography, usage), in plain \
English a reader can follow. Quote the Latin words concerned, in italics with asterisks \
(*dedit*), copied exactly from the Latin.
- At most two sentences, about 60 words. No hedging filler; if the record shows the point is \
genuinely uncertain, say plainly that the reading is uncertain and what the alternative is.
- NEVER mention translations, translators, candidates, versions, drafts, judges, reviewers, \
models, software, errors found by anyone, or 'A', 'B', 'C', 'D'. Speak as the editor of this \
edition about the Latin and the English printed here.
- "latin_anchor" must be a short phrase (1-8 words) copied EXACTLY from the LATIN below, occurring \
exactly once in it: the Latin words the note is about.
- "anchor" must be a short phrase (1-8 words) copied EXACTLY from the printed English, occurring \
exactly once in it, at the point where the note belongs.
- If the editor's record says the reading needs a human decision or is uncertain, the note must \
say the reading is uncertain.

Output a SINGLE valid JSON object, no markdown, no prose, EXACTLY one of:
{"note": null}
{"latin_anchor": "<phrase from the Latin>", "anchor": "<phrase from the English>", "note": "<the note>"}

LATIN:
__LATIN__

ENGLISH AS PRINTED:
__ENGLISH__

EDITOR'S RECORD (internal working notes: the letters A-D in it label internal drafts and mean nothing to a reader; use the reasoning, never the letters or the idea of drafts):
Decision: __DECISION__
__FLAGS__Claims examined and how they were ruled:
__RULINGS__
"""


def _read_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def printed_english(seg: dict) -> str:
    hist = seg.get("translation_history") or []
    return _strip_carets(hist[-1].get("english", "") if hist else "").strip()


def load_units(segments: Path, reconciled: Path, start_unit: str = START_UNIT,
               end_unit: str | None = None) -> list[dict]:
    """Units that had a model-called adjudication, with the data the notes prompt needs."""
    rec = {r["segment_id"]: r for r in _read_jsonl(reconciled)}
    out = []
    for s in _read_jsonl(segments):
        sid = s["segment_id"]
        if sid < start_unit or (end_unit and sid >= end_unit):
            continue
        r = rec.get(sid)
        if not r or not r.get("model_called"):
            continue
        out.append({"segment_id": sid, "latin": _strip_carets(s.get("latin_text", "")).strip(),
                    "english": printed_english(s), "record": r})
    return sorted(out, key=lambda u: u["segment_id"])


def build_prompt(unit: dict) -> str:
    r = unit["record"]
    flags = ""
    if r.get("needs_human"):
        flags += "Flag: the reading was left uncertain (needs a human decision).\n"
    if r.get("confidence") and r["confidence"] != "high":
        flags += f"Flag: confidence in the English was {r['confidence']}.\n"
    if r.get("manual_correction"):
        flags += f"Manual correction applied afterwards: {r['manual_correction']}\n"
    rulings = []
    for x in r.get("issue_rulings") or []:
        rulings.append(f"- claim about \"{x.get('span', '')}\": {x.get('verdict', '')} - {x.get('reason', '')}")
    return (_PROMPT.replace("__LATIN__", unit["latin"]).replace("__ENGLISH__", unit["english"])
            .replace("__DECISION__", str(r.get("decision", ""))).replace("__FLAGS__", flags)
            .replace("__RULINGS__", "\n".join(rulings) or "(none)"))


def parse_result(raw: str, english: str, latin: str | None = None) -> dict[str, Any]:
    """-> {status, anchor, latin_anchor, note}.

    status: null | ok | anchor_not_found | anchor_ambiguous | latin_anchor_not_found |
    latin_anchor_ambiguous | bad_output. The English anchor is checked first; the Latin anchor is
    checked only when *latin* is given.
    """
    try:
        obj = _extract_json_object(raw)
    except Exception:  # noqa: BLE001
        return {"status": "bad_output", "anchor": "", "latin_anchor": "", "note": ""}
    note = obj.get("note")
    if note is None or not str(note).strip():
        return {"status": "null", "anchor": "", "latin_anchor": "", "note": ""}
    anchor = str(obj.get("anchor") or "").strip()
    latin_anchor = str(obj.get("latin_anchor") or "").strip()
    n = english.count(anchor) if anchor else 0
    status = "ok" if n == 1 else ("anchor_not_found" if n == 0 else "anchor_ambiguous")
    if status == "ok" and latin is not None:
        nl = latin.count(latin_anchor) if latin_anchor else 0
        if nl != 1:
            status = "latin_anchor_not_found" if nl == 0 else "latin_anchor_ambiguous"
    return {"status": status, "anchor": anchor, "latin_anchor": latin_anchor,
            "note": re.sub(r"\s+", " ", str(note)).strip()}


def draft_unit(adapter, unit: dict, expected_model: str | None = None) -> dict[str, Any]:
    prompt = build_prompt(unit)
    t0 = time.perf_counter()
    raw, usage = complete_with_usage(adapter, prompt, expected_model=expected_model)
    parsed = parse_result(raw, unit["english"], unit["latin"])
    return {"segment_id": unit["segment_id"], **parsed, "english_sha256": sha(unit["english"]),
            "latency_s": round(time.perf_counter() - t0, 3), "usage": usage}


def draft_unit_retrying_null(adapter, unit: dict, expected_model: str | None = None,
                             max_attempts: int = 1) -> dict[str, Any]:
    """:func:`draft_unit`, re-asked while the answer is ``null``, up to *max_attempts* calls in total.

    A null is a legitimate answer, but one call is not a reliable test of it (the same unit has
    returned a note on one call and null on the next), so a null is re-asked, each time as a
    separate call. The record is the last attempt's; ``attempts`` counts calls made and
    ``attempts_cost_usd`` sums the reported cost of all of them. Non-null results (including
    anchor failures, which a rerun of the whole script retries) are returned at once.
    """
    cost, rec = 0.0, {}
    for attempt in range(1, max(1, max_attempts) + 1):
        rec = draft_unit(adapter, unit, expected_model)
        cost += float((rec.get("usage") or {}).get("total_cost_usd") or 0.0)
        if rec["status"] != "null":
            break
    rec["attempts"] = attempt
    rec["attempts_cost_usd"] = round(cost, 6)
    return rec


FINISHED = {"ok", "null"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default=None, help="required (claude-opus-4-8)")
    ap.add_argument("--provider", choices=["anthropic", "gemini", "openai"], default="anthropic")
    ap.add_argument("--segments", type=Path, default=DEFAULT_SEGMENTS)
    ap.add_argument("--reconciled", type=Path, default=DEFAULT_RECONCILED)
    ap.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    ap.add_argument("--start-unit", default=START_UNIT)
    ap.add_argument("--end-unit", default=None)
    ap.add_argument("--only", nargs="+", default=None)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--slim", action="store_true", help="Claude only: slim CLI session")
    ap.add_argument("--max-attempts", type=int, default=1,
                    help="total calls per unit while the answer is null (default 1 = no retry; "
                         "3 = the project rule: a null is re-asked, as separate calls, up to 3 times)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    if args.max_attempts < 1:
        ap.error("--max-attempts must be at least 1")
    if args.provider == "anthropic" and not args.model:
        ap.error("--model is required for the anthropic provider (the configured default is "
                 "claude-fable-5); use claude-opus-4-8")

    units = load_units(args.segments, args.reconciled, args.start_unit, args.end_unit)
    if args.only:
        units = [u for u in units if u["segment_id"] in set(args.only)]
    if args.limit:
        units = units[:args.limit]

    if args.dry_run:
        chars = sum(len(build_prompt(u)) for u in units)
        print(f"units: {len(units)}; model calls: {len(units)}; prompt chars: {chars}")
        if units:
            print(f"\n--- sample prompt ({units[0]['segment_id']}) ---\n{build_prompt(units[0])}")
        return 0

    adapter, model = _build_adapter(args.provider, args.model)
    if args.slim and args.provider == "anthropic":
        from translation_adapters import SLIM_CLI_ARGS
        adapter.extra_cli_args = SLIM_CLI_ARGS
    expected = args.model if args.provider == "anthropic" else None
    done: dict[str, dict] = {}
    if args.output.exists():
        for r in _read_jsonl(args.output):
            if r.get("status") in FINISHED:
                done[r["segment_id"]] = r
    if done:
        print(f"resuming: {len(done)} units already finished in {args.output}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in done.values()),
                           encoding="utf-8", newline="\n")
    out = args.output.open("a", encoding="utf-8", newline="\n")
    n_fail = 0
    for i, u in enumerate(units, 1):
        if u["segment_id"] in done:
            continue
        try:
            rec = draft_unit_retrying_null(adapter, u, expected, args.max_attempts)
        except ModelMismatchError:
            raise
        except Exception as exc:  # noqa: BLE001 - recorded, run continues; rerun retries
            n_fail += 1
            print(f"  {u['segment_id']}: error: {type(exc).__name__}: {str(exc)[:120]}", file=sys.stderr)
            continue
        rec["model"] = model
        rec["slim"] = bool(args.slim and args.provider == "anthropic")
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out.flush()
        if rec["status"] not in FINISHED:
            n_fail += 1
        print(f"[{i}/{len(units)}] {u['segment_id']}: {rec['status']}")
    out.close()
    print(f"\nfinished; unfinished units this run: {n_fail} (rerun to retry them)")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
