"""Turn reconciler output into a segments file the renderer/exporter can read.

reconcile_ch2.py writes one record per unit (``final_english``, base, decision, ...). The
downstream pipeline (place_markers, apply_layout, export_latex_facing) reads a segments JSONL
with the usual record shape. This script builds that file: each record of the *template*
segments file (ids, Latin, markers, source lines, order) gets a single
``translation_history`` entry, stage ``reconciled``, holding the reconciler's English.

Previously this step was a one-off with no script (ch2). Reproducibility is covered by a test
that regenerates ch2's committed file.

Every template unit must have a reconciler record and vice versa; anything else is an error
(nothing is written), so a partial reconcile can never produce a file that looks complete.

Usage:
    python reconciled_to_segments.py \
        --template 03_segmented_text/part1/segments_sentences_xpage.jsonl \
        --start-unit seg_p0032 --end-unit seg_p0046 \
        --reconciled 04_translation_work/ab/antiquitates_ch1/reconciled/reconciled_opus48.jsonl \
        --output 03_segmented_text/part1/segments_sentences_xpage_reconciled_ch1.jsonl \
        [--model-label "reconciled(opus-4.8)"]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DEFAULT_LABEL = "reconciled(opus-4.8)"


def read(path: Path) -> list[dict]:
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def convert(template: list[dict], reconciled: list[dict], model_label: str = DEFAULT_LABEL
            ) -> tuple[list[dict], list[str]]:
    """Return (records, problems). Records follow the template's order and fields."""
    rec = {r["segment_id"]: r for r in reconciled if (r.get("final_english") or "").strip()}
    problems: list[str] = []
    tids = [t["segment_id"] for t in template]
    for sid in tids:
        if sid not in rec:
            problems.append(f"{sid}: no reconciled English")
    for sid in sorted(set(rec) - set(tids)):
        problems.append(f"{sid}: reconciled but not in the template")
    out = []
    for t in template:
        r = rec.get(t["segment_id"])
        if r is None:
            continue
        new = {k: v for k, v in t.items()
               if k not in ("translation_history", "final_english", "translation_status")}
        new["translation_history"] = [{"version": 1, "stage": "reconciled",
                                       "english": r["final_english"].strip(), "model": model_label}]
        new["final_english"] = ""
        new["translation_status"] = "reconciled"
        out.append(new)
    return out, problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--template", type=Path, required=True)
    ap.add_argument("--start-unit", default=None, help="first segment id included")
    ap.add_argument("--end-unit", default=None, help="segment ids >= this are excluded")
    ap.add_argument("--reconciled", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--model-label", default=DEFAULT_LABEL)
    args = ap.parse_args(argv)

    template = [t for t in read(args.template)
                if (not args.start_unit or t["segment_id"] >= args.start_unit)
                and (not args.end_unit or t["segment_id"] < args.end_unit)]
    out, problems = convert(template, read(args.reconciled), args.model_label)
    if problems:
        print("NOT WRITTEN; problems:", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
        return 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8")
    print(f"wrote {len(out)} records to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
