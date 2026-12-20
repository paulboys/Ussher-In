"""Calibrate the reference-free signal (CometKiwi) against reference-based COMET.

The paper leans on CometKiwi for the sixteen chapters with no human reference.
Chapter 2 is the one chapter where BOTH a reference-free score (CometKiwi:
src+mt) and a reference-based score (COMET vs Baker: src+mt+ref) can be computed
per unit — so it is the only place we can ask, directly, whether the reference-
free signal tracks the reference-based one. This script computes CometKiwi on the
same ch2 units already COMET-scored in ``baker_scores_<label>.jsonl`` and reports
the per-unit correlation (Pearson + Spearman).

Usage
-----
    python cometkiwi_calibration.py --labels opus-4-8 gemini-3-1-pro

Writes ``cometkiwi_calibration_<labels>.json`` + a per-unit jsonl in the bench dir.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

from scipy import stats  # type: ignore

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

_HERE = Path(__file__).resolve().parent
WORKSPACE = _HERE.parent.parent
BENCH_DIR = WORKSPACE / "04_translation_work" / "ab" / "antiquitates_ch2" / "baker_benchmark"
KIWI_MODEL = "Unbabel/wmt22-cometkiwi-da"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--labels", nargs="+", default=["opus-4-8"],
                    help="System labels whose baker_scores_<label>.jsonl to pool.")
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--gpus", type=int, default=0)
    args = ap.parse_args(argv)

    rows: list[dict] = []
    for label in args.labels:
        path = BENCH_DIR / f"baker_scores_{label}.jsonl"
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            rows.append({
                "label": label,
                "unit_id": r["unit_id"],
                "latin": r["latin"],
                "mt_english": r["mt_english"],
                "comet": float(r["comet"]),
            })
    if not rows:
        print("ERROR: no rows loaded.", file=sys.stderr)
        return 2

    print(f"Loading {KIWI_MODEL} ...")
    from comet import download_model, load_from_checkpoint  # type: ignore
    model = load_from_checkpoint(download_model(KIWI_MODEL))

    data = [{"src": r["latin"], "mt": r["mt_english"]} for r in rows]  # reference-free
    out = model.predict(data, batch_size=args.batch_size, gpus=args.gpus)
    kiwi = [float(s) for s in out.scores]
    comet = [r["comet"] for r in rows]

    pear_r, pear_p = stats.pearsonr(comet, kiwi)
    spear_r, spear_p = stats.spearmanr(comet, kiwi)

    per_unit = BENCH_DIR / ("cometkiwi_calibration_" + "_".join(args.labels) + ".jsonl")
    with per_unit.open("w", encoding="utf-8") as fh:
        for r, k in zip(rows, kiwi):
            fh.write(json.dumps({
                "label": r["label"], "unit_id": r["unit_id"],
                "comet": round(r["comet"], 4), "cometkiwi": round(k, 4),
            }, ensure_ascii=False) + "\n")

    result = {
        "note": (
            "Per-unit calibration of reference-free CometKiwi against reference-based "
            "COMET (vs Baker) on ch2. If CometKiwi tracks COMET here, it is some "
            "evidence the reference-free signal is meaningful on the 16 chapters with "
            "no reference; a weak correlation would undercut that assumption."
        ),
        "kiwi_model": KIWI_MODEL,
        "comet_model": "Unbabel/wmt22-comet-da",
        "labels": args.labels,
        "n_units": len(rows),
        "comet_mean": round(statistics.mean(comet), 4),
        "cometkiwi_mean": round(statistics.mean(kiwi), 4),
        "pearson_r": round(float(pear_r), 4),
        "pearson_p": round(float(pear_p), 6),
        "spearman_r": round(float(spear_r), 4),
        "spearman_p": round(float(spear_p), 6),
    }
    out_json = BENCH_DIR / ("cometkiwi_calibration_" + "_".join(args.labels) + ".json")
    out_json.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"\nwrote {out_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
