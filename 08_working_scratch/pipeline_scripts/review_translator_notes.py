"""review_translator_notes.py - Claude CLI review of translator notes that fail the lint.

Runs after ``lint_translator_notes.py``. Every note the lint flags (and that no approval already
covers) is shown to Claude with the Latin, the printed English, the editor's adjudication
record and the lint problems, and Claude either

  approve   the note is accurate as written and the ONLY flagged problems are deliberate
            citations of a dictionary form / expansion / contrasting form that is not in the
            unit's Latin (``latin_not_in_unit``). Only that class can be approved.
  update    returns a corrected note with both anchors. The update must pass the lint on its own
            (no waiver); otherwise it is retried, up to ``--max-attempts`` calls in total.

Decisions go to the review file that ``lint_translator_notes.py`` reads (one record per unit,
the latest replaces an earlier one), and a reviewed notes file holds the notes as they now
stand (updated notes replace the originals; the original text is kept in ``original_note``).
A unit still failing after the attempts is ``unresolved``: nothing is approved or replaced and
the exit status is 1.

Limit: this is a same-family model reviewing its own drafting pass. It is a consistency and
rule check, not an independent accuracy check (that is the separate cross-family check).

Usage:
    python review_translator_notes.py --model claude-opus-4-8 --slim \\
        --notes .../translator_notes.jsonl [--dry-run]
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from draft_translator_notes import (  # noqa: E402
    DEFAULT_RECONCILED, DEFAULT_SEGMENTS, START_UNIT, _read_jsonl, load_units, parse_result, sha,
)
from lint_translator_notes import apply_waiver, lint_record, load_waivers  # noqa: E402
from reconcile_ch2 import _build_adapter  # noqa: E402
from translation_adapters import ModelMismatchError, _extract_json_object, complete_with_usage  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

WAIVABLE = ("latin_not_in_unit",)   # the only problem class that may be approved rather than fixed

_PROMPT = """You are the final reviewer of a reader-facing footnote in a facing-page scholarly \
edition of an early-modern Latin work (James Ussher's 'Britannicarum Ecclesiarum Antiquitates', \
1639): Latin on the left page, a modern English translation on the right. An automatic check has \
flagged the footnote below. Decide whether to APPROVE it as written or UPDATE it.

APPROVE only if BOTH hold:
 1. every flagged problem is `latin_not_in_unit:<word>`: the note italicises a word that is not in \
the unit's Latin; and
 2. each such word is a deliberate, clearly signalled citation of a dictionary form, an expansion \
of an abbreviation, or a contrasting form (for example 'the dative, not the genitive *regis*', 'the abbreviation \
*ep.* is *epistola*'), the note is accurate about the Latin, and it adds no claim the Latin and the \
editor's record do not support.
Any other flagged problem (banned term, length, anchor, stale) cannot be approved: UPDATE.
If the note is inaccurate, unsupported, unclear, or presents a word that is not in the Latin as if \
it were, UPDATE.

An UPDATE must follow the drafting rules:
- The LATIN is the authority. Ground every statement in the Latin wording and in the editor's \
record. Add no new interpretation, historical claim or source that the record does not support.
- Plain English a reader can follow. Latin words in italics with asterisks (*dedit*). Any italic \
Latin word that is not in the unit's Latin must be clearly marked as a dictionary form, expansion \
or contrast; prefer citing only words that ARE in the Latin.
- At most two sentences, about 60 words. If the reading is genuinely uncertain, say so plainly.
- NEVER mention translations, translators, candidates, versions, drafts, judges, reviewers, models, \
software, or 'A', 'B', 'C', 'D'. Speak as the editor about the Latin and the English printed here.
- "latin_anchor": 1-8 words copied EXACTLY from the LATIN below, occurring exactly once in it.
- "anchor": 1-8 words copied EXACTLY from the printed English, occurring exactly once in it.

Output a SINGLE valid JSON object, no markdown, no prose, EXACTLY one of:
{"verdict": "approve", "reason": "<one sentence>"}
{"verdict": "update", "latin_anchor": "<phrase from the Latin>", "anchor": "<phrase from the English>", \
"note": "<the corrected note>", "reason": "<one sentence on what you changed and why>"}

LATIN:
__LATIN__

ENGLISH AS PRINTED:
__ENGLISH__

FOOTNOTE UNDER REVIEW:
Latin anchor: __LATIN_ANCHOR__
English anchor: __ANCHOR__
Note: __NOTE__

FLAGGED PROBLEMS: __PROBLEMS__

EDITOR'S RECORD (internal working notes: the letters A-D in it label internal drafts and mean \
nothing to a reader; use the reasoning, never the letters or the idea of drafts):
Decision: __DECISION__
Claims examined and how they were ruled:
__RULINGS__
"""


def build_review_prompt(unit: dict, rec: dict, problems: list[str]) -> str:
    r = unit["record"]
    rulings = [f"- claim about \"{x.get('span', '')}\": {x.get('verdict', '')} - {x.get('reason', '')}"
               for x in r.get("issue_rulings") or []]
    return (_PROMPT.replace("__LATIN__", unit["latin"]).replace("__ENGLISH__", unit["english"])
            .replace("__LATIN_ANCHOR__", rec.get("latin_anchor") or "(none)")
            .replace("__ANCHOR__", rec.get("anchor") or "(none)").replace("__NOTE__", rec.get("note") or "")
            .replace("__PROBLEMS__", ", ".join(problems))
            .replace("__DECISION__", str(r.get("decision", "")))
            .replace("__RULINGS__", "\n".join(rulings) or "(none)"))


def is_waivable(problems: list[str]) -> bool:
    return bool(problems) and all(any(p == w or p.startswith(w + ":") for w in WAIVABLE) for p in problems)


def review_unit(adapter, unit: dict, rec: dict, problems: list[str], expected_model: str | None,
                max_attempts: int = 3) -> dict[str, Any]:
    """-> {outcome: approved|updated|unresolved, ...}. Every attempt is a separate call."""
    cost, why = 0.0, ""
    for attempt in range(1, max(1, max_attempts) + 1):
        raw, usage = complete_with_usage(adapter, build_review_prompt(unit, rec, problems),
                                         expected_model=expected_model)
        cost += float((usage or {}).get("total_cost_usd") or 0.0)
        try:
            obj = _extract_json_object(raw)
        except Exception:  # noqa: BLE001
            why = "bad_output"
            continue
        verdict, reason = obj.get("verdict"), str(obj.get("reason") or "").strip()
        if verdict == "approve":
            if is_waivable(problems):
                return {"outcome": "approved", "reason": reason, "attempts": attempt,
                        "cost_usd": round(cost, 6), "usage": usage}
            why = "approve_not_allowed"          # a non-waivable problem cannot be approved
            continue
        if verdict == "update":
            parsed = parse_result(json.dumps({"latin_anchor": obj.get("latin_anchor"),
                                              "anchor": obj.get("anchor"), "note": obj.get("note")}),
                                  unit["english"], unit["latin"])
            new = {**parsed, "segment_id": rec["segment_id"], "english_sha256": sha(unit["english"])}
            probs = lint_record(new, unit["latin"], unit["english"]) if parsed["status"] == "ok" \
                else [f"status:{parsed['status']}"]
            if not probs:
                return {"outcome": "updated", "record": new, "reason": reason, "attempts": attempt,
                        "cost_usd": round(cost, 6), "usage": usage}
            why = "update_fails_lint:" + ",".join(probs)
            continue
        why = f"bad_verdict:{verdict}"
    return {"outcome": "unresolved", "reason": why, "attempts": max(1, max_attempts),
            "cost_usd": round(cost, 6)}


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
                    encoding="utf-8", newline="\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notes", type=Path, required=True)
    ap.add_argument("--segments", type=Path, default=DEFAULT_SEGMENTS)
    ap.add_argument("--reconciled", type=Path, default=DEFAULT_RECONCILED)
    ap.add_argument("--start-unit", default=START_UNIT, help="first segment id (default: ch2; use seg_p0032 for ch1)")
    ap.add_argument("--end-unit", default=None, help="segment ids >= this are excluded")
    ap.add_argument("--review", type=Path, default=None,
                    help="decisions file (default: translator_notes_review.jsonl beside --notes)")
    ap.add_argument("--output", type=Path, default=None,
                    help="reviewed notes (default: <notes stem>_reviewed.jsonl beside --notes)")
    ap.add_argument("--model", default=None, help="required (claude-opus-4-8)")
    ap.add_argument("--slim", action="store_true", help="slim CLI session")
    ap.add_argument("--max-attempts", type=int, default=3)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    if not args.model:
        ap.error("--model is required (the configured default is claude-fable-5); use claude-opus-4-8")
    review_path = args.review or args.notes.parent / "translator_notes_review.jsonl"
    out_path = args.output or args.notes.with_name(args.notes.stem + "_reviewed.jsonl")

    units = {u["segment_id"]: u for u in load_units(args.segments, args.reconciled, args.start_unit, args.end_unit)}
    recs = _read_jsonl(args.notes)
    decisions = {r["segment_id"]: r for r in (_read_jsonl(review_path) if review_path.exists() else [])}
    waivers = load_waivers(review_path)

    todo = []
    for r in recs:
        u = units.get(r["segment_id"])
        if r.get("status") == "null" or u is None:
            continue
        probs = apply_waiver(lint_record(r, u["latin"], u["english"]), r, waivers.get(r["segment_id"]))
        d = decisions.get(r["segment_id"])
        if not probs or (d and d.get("source_note_sha256") == sha(r.get("note") or "")
                         and d.get("decision") in ("updated", "approved")):
            continue
        todo.append((r, u, probs))

    print(f"notes: {len(recs)}; flagged and not yet reviewed: {len(todo)}")
    if args.dry_run:
        for r, u, probs in todo:
            print(f"  {r['segment_id']}: {', '.join(probs)}")
        if todo:
            print(f"\n--- sample prompt ({todo[0][0]['segment_id']}) ---\n"
                  f"{build_review_prompt(todo[0][1], todo[0][0], todo[0][2])}")
        return 0

    adapter, model = _build_adapter("anthropic", args.model)
    if args.slim:
        from translation_adapters import SLIM_CLI_ARGS
        adapter.extra_cli_args = SLIM_CLI_ARGS
    today = datetime.date.today().isoformat()
    n_unresolved = 0
    for r, u, probs in todo:
        t0 = time.perf_counter()
        try:
            res = review_unit(adapter, u, r, probs, args.model, args.max_attempts)
        except ModelMismatchError:
            raise
        except Exception as exc:  # noqa: BLE001 - recorded as unresolved; rerun retries
            res = {"outcome": "unresolved", "reason": f"{type(exc).__name__}: {str(exc)[:120]}",
                   "attempts": 1, "cost_usd": 0.0}
        sid = r["segment_id"]
        d = {"segment_id": sid, "decision": res["outcome"], "reason": res["reason"],
             "source_note_sha256": sha(r.get("note") or ""), "flagged": probs,
             "attempts": res["attempts"], "cost_usd": res["cost_usd"],
             "decided_by": f"{model} (CLI review)", "date": today,
             "latency_s": round(time.perf_counter() - t0, 3)}
        if res["outcome"] == "approved":
            d.update(waive=list(WAIVABLE), note_sha256=sha(r["note"]), note_approved=r["note"])
        elif res["outcome"] == "updated":
            new = res["record"]
            d.update(note_sha256=sha(new["note"]), note_updated=new["note"],
                     updated_record={**new, "original_note": r.get("note"),
                                     "original_anchor": r.get("anchor"),
                                     "original_latin_anchor": r.get("latin_anchor"),
                                     "reviewed": "updated", "model": model, "slim": bool(args.slim)})
        else:
            n_unresolved += 1
        decisions[sid] = d
        print(f"  {sid}: {res['outcome']} (attempts {res['attempts']}) - {res['reason'][:100]}")
        _write_jsonl(review_path, list(decisions.values()))   # saved after every unit (resumable)

    # reviewed notes: originals, with updated notes substituted and approvals marked
    out_rows = []
    for r in recs:
        d = decisions.get(r["segment_id"])
        same = bool(d) and d.get("source_note_sha256") == sha(r.get("note") or "")
        if same and d.get("decision") == "updated" and d.get("updated_record"):
            out_rows.append(d["updated_record"])
        elif d and d.get("decision") == "approved" and d.get("note_sha256") == sha(r.get("note") or ""):
            out_rows.append({**r, "reviewed": "approved"})
        else:
            out_rows.append(r)
    _write_jsonl(out_path, out_rows)
    print(f"\nreviewed notes: {out_path}\ndecisions: {review_path}\nunresolved: {n_unresolved}")
    return 1 if n_unresolved else 0


if __name__ == "__main__":
    raise SystemExit(main())
