"""freeze_translator_notes.py - build the final-candidate translator-notes file for the exporter.

Takes the notes as they now stand (reviewed file + hand-written notes), keeps every record that
carries a note, and attaches the evidence a reviewer needs, so the notes can be printed as a
PROVISIONAL starting point for reviewers with Latin training:

  flags.hard        lint problems that block printing (leaks, anchors, stale English, status)
  flags.advisory    lint problems that do not block (cited non-Latin words, length)
  flags.waived      the decision that covered a lint problem, if any (approval by review)
  flags.review      model_updated | model_approved | human_corrected | hand | None, plus unresolved
  flags.gemini      verdict + reason from the cross-family check, ``current`` only if it was made
                    on exactly this note text (a redrafted note has ``not_rechecked``)
  flags.human       the editor's verdict on the Gemini finding, when one was recorded
  review_priority   1 = look first (Gemini wrong/doubtful on this text, or redrafted and not
                    re-checked); 2 = advisories, unresolved review, or hand note; 3 = everything else
  blocking          true when flags.hard is non-empty; the exporter refuses these

Footnote NUMBERS are not assigned here: the exporter numbers the notes continuously through the
chapter (numerals for translator's notes; Ussher's original lettered notes are untouched), so a
note added later does not need manual renumbering.

Usage:
    python freeze_translator_notes.py --notes .../translator_notes_reviewed.jsonl
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from draft_translator_notes import DEFAULT_RECONCILED, DEFAULT_SEGMENTS, START_UNIT, _read_jsonl, load_units, sha  # noqa: E402
from lint_translator_notes import apply_waiver, lint_record, load_waivers, split_problems  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def build_flags(rec: dict, unit: dict | None, waiver: dict | None, decision: dict | None,
                gemini: dict | None) -> dict:
    note_sha = sha(rec.get("note") or "")
    raw = lint_record(rec, unit["latin"], unit["english"]) if unit else ["unit_missing"]
    hard, soft = split_problems(apply_waiver(raw, rec, waiver))
    if rec.get("source") == "hand":
        review = "hand"
    elif rec.get("reviewed") in ("human_corrected", "updated", "approved"):
        review = {"updated": "model_updated", "approved": "model_approved"}.get(rec["reviewed"], rec["reviewed"])
    else:
        review = None
    d = decision or {}
    g = None
    if gemini:
        g = {"verdict": gemini["verdict"], "reason": gemini.get("reason", ""),
             "current": gemini.get("note_sha256") == note_sha}
        if not g["current"]:
            g["verdict"], g["reason"], g["superseded_verdict"] = "not_rechecked", "", gemini["verdict"]
    return {"hard": hard, "advisory": soft,
            "waived": (d.get("decision") if waiver and waiver.get("note_sha256") == note_sha else None),
            "review": review, "review_unresolved": d.get("decision") == "unresolved" and review is None,
            "gemini": g, "human": d.get("human_verdict")}


def priority(rec: dict, f: dict) -> int:
    g = f["gemini"]
    if g and ((g["current"] and g["verdict"] in ("wrong", "doubtful")) or g["verdict"] == "not_rechecked"):
        return 1
    if f["advisory"] or f["review_unresolved"] or f["review"] == "hand":
        return 2
    return 3


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notes", type=Path, required=True)
    ap.add_argument("--hand", type=Path, default=None, help="hand-written notes (default: translator_notes_hand.jsonl beside --notes)")
    ap.add_argument("--review", type=Path, default=None)
    ap.add_argument("--gemini", type=Path, default=None)
    ap.add_argument("--segments", type=Path, default=DEFAULT_SEGMENTS)
    ap.add_argument("--reconciled", type=Path, default=DEFAULT_RECONCILED)
    ap.add_argument("--start-unit", default=START_UNIT, help="first segment id (default: ch2; use seg_p0032 for ch1)")
    ap.add_argument("--end-unit", default=None, help="segment ids >= this are excluded")
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args(argv)
    d = args.notes.parent
    hand_p = args.hand or d / "translator_notes_hand.jsonl"
    review_p = args.review or d / "translator_notes_review.jsonl"
    gem_p = args.gemini or args.notes.with_name(args.notes.stem + "_gemini_check.jsonl")
    out_p = args.output or d / "translator_notes_final_candidate.jsonl"

    units = {u["segment_id"]: u for u in load_units(args.segments, args.reconciled, args.start_unit, args.end_unit)}
    decisions = {r["segment_id"]: r for r in (_read_jsonl(review_p) if review_p.exists() else [])}
    gem = {r["segment_id"]: r for r in (_read_jsonl(gem_p) if gem_p.exists() else [])}
    waivers = load_waivers(review_p)
    recs = [r for r in _read_jsonl(args.notes) if r.get("status") == "ok"]
    if hand_p.exists():
        recs += [{**r, "source": "hand"} for r in _read_jsonl(hand_p)]
    # a hand note on a unit that also has a model note is an additional note, so key by (unit, source)
    out = []
    for r in recs:
        sid = r["segment_id"]
        u = units.get(sid)
        if u is None and r.get("source") == "hand":   # hand notes may sit on a unit with no model call
            from draft_translator_notes import printed_english  # noqa: WPS433
            from mqm_judge import _strip_carets  # noqa: WPS433
            s = next((x for x in _read_jsonl(args.segments) if x["segment_id"] == sid), None)
            if s:
                u = {"latin": _strip_carets(s.get("latin_text", "")).strip(), "english": printed_english(s)}
        f = build_flags(r, u, waivers.get(sid), decisions.get(sid), None if r.get("source") == "hand" else gem.get(sid))
        rec = {"segment_id": sid, "source": r.get("source", "model"), "latin_anchor": r.get("latin_anchor"),
               "anchor": r.get("anchor"), "anchor_pos": (u["english"].find(r.get("anchor") or "") if u else -1),
               "note": r["note"], "english_sha256": r.get("english_sha256"), "flags": f,
               "review_priority": priority(r, f), "blocking": bool(f["hard"]), "provisional": True}
        out.append(rec)
    out.sort(key=lambda x: (x["segment_id"], x["anchor_pos"]))
    out_p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8", newline="\n")
    pri = {p: sum(r["review_priority"] == p for r in out) for p in (1, 2, 3)}
    print(f"notes: {len(out)} (hand: {sum(r['source'] == 'hand' for r in out)}); blocking: "
          f"{sum(r['blocking'] for r in out)}; with advisories: {sum(bool(r['flags']['advisory']) for r in out)}; "
          f"priority {pri}\noutput: {out_p}")
    return 1 if any(r["blocking"] for r in out) else 0


if __name__ == "__main__":
    raise SystemExit(main())
