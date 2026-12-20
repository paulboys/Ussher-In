"""Paired statistical comparison of two systems' Baker-COMET scores.

Reads ``baker_scores_<A>.jsonl`` and ``baker_scores_<B>.jsonl`` from the ch2
Baker benchmark dir, pairs per-unit COMET by ``unit_id`` (inner join), and runs a
paired t-test and a Wilcoxon signed-rank test — the same two tests reported for
the Fable-5 vs Opus-4.8 comparison in whitepaper §7.3, now via ``scipy.stats``.

Usage
-----
    python baker_paired_compare.py --a opus-4-8 --b gemini-3-1-pro

Writes ``baker_paired_<A>_vs_<B>.json`` next to the score files and prints it.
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


def _load(label: str) -> dict[str, float]:
    path = BENCH_DIR / f"baker_scores_{label}.jsonl"
    scores: dict[str, float] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        scores[r["unit_id"]] = float(r["comet"])
    return scores


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--a", required=True, help="First system label (e.g. opus-4-8).")
    ap.add_argument("--b", required=True, help="Second system label (e.g. gemini-3-1-pro).")
    args = ap.parse_args(argv)

    a_scores = _load(args.a)
    b_scores = _load(args.b)
    common = sorted(set(a_scores) & set(b_scores))
    if not common:
        print("ERROR: no shared unit_ids between the two score files.", file=sys.stderr)
        return 2

    a = [a_scores[u] for u in common]
    b = [b_scores[u] for u in common]
    deltas = [bi - ai for ai, bi in zip(a, b)]  # b - a

    a_wins = sum(1 for d in deltas if d < 0)   # a higher
    b_wins = sum(1 for d in deltas if d > 0)   # b higher
    ties = sum(1 for d in deltas if d == 0)

    t_stat, t_p = stats.ttest_rel(b, a)
    # Wilcoxon signed-rank; drops zero-differences (zero_method='wilcox').
    try:
        w_stat, w_p = stats.wilcoxon(b, a, zero_method="wilcox", correction=False,
                                     method="approx")
        w_stat, w_p = float(w_stat), float(w_p)
    except ValueError as exc:  # e.g. all-zero differences
        w_stat, w_p = None, None
        w_note = f"wilcoxon not computed: {exc}"
    else:
        w_note = "scipy.stats.wilcoxon(zero_method='wilcox', method='approx')"

    pooled_score_stdev = statistics.stdev(a + b)
    mean_delta = statistics.mean(deltas)
    ratio = (abs(pooled_score_stdev / mean_delta) if mean_delta else float("inf"))

    result = {
        "note": (
            f"Paired COMET comparison of '{args.a}' vs '{args.b}' on the ch2 Baker "
            f"benchmark (n={len(common)} shared units). Reference-based "
            f"Unbabel/wmt22-comet-da. Paired t and Wilcoxon signed-rank via scipy."
        ),
        "a_label": args.a,
        "b_label": args.b,
        "n_paired_units": len(common),
        "a_mean_comet": round(statistics.mean(a), 4),
        "b_mean_comet": round(statistics.mean(b), 4),
        "mean_delta_b_minus_a": round(mean_delta, 4),
        "stdev_of_per_unit_deltas": round(statistics.stdev(deltas), 4) if len(deltas) > 1 else None,
        "pooled_per_unit_score_stdev": round(pooled_score_stdev, 4),
        "score_stdev_vs_delta_ratio": (
            f"score sd is about {ratio:.0f}x the mean delta" if mean_delta else "delta is 0"
        ),
        "per_unit_wins": {args.a: a_wins, args.b: b_wins, "ties": ties},
        "paired_t": round(float(t_stat), 4),
        "paired_t_p_two_tailed": round(float(t_p), 4),
        "wilcoxon_statistic": (round(w_stat, 4) if w_stat is not None else None),
        "wilcoxon_p_two_tailed": (round(w_p, 4) if w_p is not None else None),
        "wilcoxon_method": w_note,
        "conclusion": (
            "The two systems are not statistically distinguishable on this "
            "benchmark (neither test rejects at conventional levels)."
            if (t_p >= 0.05 and (w_p is None or w_p >= 0.05))
            else "At least one test rejects the null at p<0.05 — the systems differ."
        ),
    }

    out = BENCH_DIR / f"baker_paired_{args.a}_vs_{args.b}.json"
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"\nwrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
