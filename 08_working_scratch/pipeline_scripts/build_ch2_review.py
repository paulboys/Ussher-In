"""build_ch2_review.py - render the ch2 reconciliation into (1) a translation-notes file (all units)
and (2) a review worksheet for Justin (selected units). Read-only over existing outputs.

Worksheet selection (any of): reconciler set needs_human; reconciler confidence != high;
a judge issue the reconciler REJECTED where that judge issue was major/critical; a manual correction.
Decision text uses the blind letters A-D the reconciler saw; each unit prints its letter->model legend.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

AB = Path("04_translation_work/ab/antiquitates_ch2")
SEG = Path("03_segmented_text/part1/segments_sentences_xpage_reconciled.jsonl")
MERGED = {m: AB / "mqm/merged" / f"merged_{m}.jsonl" for m in ("opus48", "gemini31", "gpt61sol")}


def _jl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def _norm(s: str) -> str:
    return " ".join((s or "").lower().split())


def judge_sev(merged_by_cand, cand, sid, span):
    m = merged_by_cand.get(cand, {}).get(sid)
    out = []
    if m:
        for judge, issues in m["issues"].items():
            for i in issues:
                a, b = _norm(i.get("span", "")), _norm(span)
                if a and b and (a in b or b in a):
                    out.append(i.get("severity", "?"))
    return sorted(set(out), key=["critical", "major", "minor"].index) if out else []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reconciled", type=Path, default=AB / "reconciled/reconciled_opus48.jsonl")
    ap.add_argument("--out-dir", type=Path, default=AB / "reconciled")
    ap.add_argument("--segments", type=Path, default=SEG, help="segments file with the Latin per unit")
    ap.add_argument("--merged-dir", type=Path, default=AB / "mqm/merged",
                    help="dir with merged_<candidate>.jsonl (merge_mqm_issues.py)")
    ap.add_argument("--merged-candidates", nargs="+", default=list(MERGED),
                    help="candidate keys of the merged_*.jsonl files")
    ap.add_argument("--chapter", default="2", help="chapter number for headings")
    ap.add_argument("--pages", default="46-68", help="page range text for headings")
    ap.add_argument("--models-desc", default="four blind-labelled candidates (Opus 4.8, Fable 5, Gemini 3.1 Pro, "
                    "GPT-6.1-Sol), the judges' issue lists, and Baker (1930) where aligned",
                    help="what the reconciler was shown")
    ap.add_argument("--reconciler-desc", default="Claude Opus 4.8")
    a = ap.parse_args()

    a.out_dir.mkdir(parents=True, exist_ok=True)
    recs = _jl(a.reconciled)
    latin = {s["segment_id"]: s["latin_text"] for s in _jl(a.segments)}
    merged_by_cand = {k: {m["segment_id"]: m for m in _jl(a.merged_dir / f"merged_{k}.jsonl")}
                      for k in a.merged_candidates if (a.merged_dir / f"merged_{k}.jsonl").exists()}

    notes = [f"# Antiquitates ch. {a.chapter} (pp. {a.pages}): reconciliation translation notes", "",
             f"{len(recs)} units. Reconciler: {a.reconciler_desc}, shown {a.models_desc}. "
             "Decision text refers to the blind letters; the legend under each unit maps letters to models. "
             "Issue rulings are the reconciler's verdicts on judge claims, not independent verification.", ""]
    sheet_items = []
    for r in recs:
        sid = r["segment_id"]
        order = r.get("candidate_order") or {}
        legend = ", ".join(f"{k}={v}" for k, v in sorted(order.items())) or "n/a (no model call)"
        notes += [f"## {sid}", "", f"**Latin:** {latin.get(sid, '')}", "", f"**Final:** {r['final_english']}", "",
                  f"- Base: {r.get('base')} · confidence: {r.get('confidence')} · needs human: {r.get('needs_human')}"
                  f"{' · MANUAL CORRECTION: ' + r['manual_correction'] if r.get('manual_correction') else ''}",
                  f"- Legend: {legend}", f"- Decision: {r.get('decision', '')}"]
        why = []
        if r.get("needs_human"):
            why.append("reconciler flagged needs_human")
        if r.get("confidence") not in (None, "high") and r.get("model_called"):
            why.append(f"confidence {r.get('confidence')}")
        if r.get("manual_correction"):
            why.append("manual correction")
        for k in r.get("issue_rulings") or []:
            cand = k.get("candidate")
            sev = judge_sev(merged_by_cand, cand, sid, k.get("span", ""))
            tag = f" [judge severity: {'/'.join(sev)}]" if sev else ""
            notes.append(f"- Issue on {cand} `{k.get('span', '')}` → **{k.get('verdict')}**{tag}: {k.get('reason', '')}")
            if k.get("verdict") == "reject" and any(s in ("major", "critical") for s in sev):
                why.append(f"rejected major judge issue on {cand}: `{k.get('span', '')}`")
        if r.get("baker_note"):
            notes.append(f"- Baker: {r['baker_note']}")
        notes.append("")
        if why:
            sheet_items.append((r, why, legend))

    (a.out_dir / "translation_notes.md").write_text("\n".join(notes), encoding="utf-8", newline="\n")

    ws = [f"# Ch. {a.chapter} reconciled translation: review worksheet (for Justin)", "",
          f"**Status: UNREVIEWED.** {len(sheet_items)} of {len(recs)} units, chosen because the reconciler flagged them, "
          "was not highly confident, rejected a major-severity judge claim, or was manually corrected. "
          "Units not listed were not examined by a human; absence from this list is not evidence they are correct.",
          "Judge and reconciler outputs are model claims against the Latin, not a key. Full per-unit reasoning is in "
          "`translation_notes.md`.", "",
          "For each: `[ ] accept final` `[ ] accept, change:` `[ ] reject: ______`", "", "---", ""]
    for n, (r, why, legend) in enumerate(sheet_items, 1):
        sid = r["segment_id"]
        ws += [f"### R-{n:02d}  ·  `{sid}`", "", f"**Why listed:** {'; '.join(why)}", "",
               f"**Latin:** {latin.get(sid, '')}", "", f"**Reconciled English:** {r['final_english']}", "",
               f"**Reconciler's decision** (base {r.get('base')}; {legend}): {r.get('decision', '')}", ""]
        for k in r.get("issue_rulings") or []:
            if k.get("verdict") == "reject":
                ws.append(f"- Rejected claim on {k.get('candidate')} `{k.get('span', '')}`: {k.get('reason', '')}")
        if r.get("baker_note"):
            ws.append(f"- Baker: {r['baker_note']}")
        ws += ["", "`[ ] accept final`   `[ ] accept, change:`   `[ ] reject:`", "", "---", ""]
    (a.out_dir / "review_worksheet.md").write_text("\n".join(ws), encoding="utf-8", newline="\n")
    print(f"notes: {len(recs)} units; worksheet: {len(sheet_items)} units")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
