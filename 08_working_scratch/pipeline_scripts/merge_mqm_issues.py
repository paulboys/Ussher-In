"""merge_mqm_issues.py - per-unit merge of MQM issue lists from several judges (read-only analysis).

For each translation it takes the judge outputs written by ``mqm_judge.py`` (records with
``segment_id``, ``n_issues``, ``issues=[{severity, dimension, error_type, span, description}]``,
the schema produced by ``mqm_judge._parse_output``) and classifies every unit:

  both_agree   every judge flagged the unit (n_issues > 0)
  single_judge only some judges flagged it (needs review); the flagging judges are listed
  clean        no judge flagged it
  unscored     a judge has no valid record for the unit (n_issues is None / missing)

With a single judge a unit can only be ``single_judge`` or ``clean``: agreement is not
measurable, and the report says so rather than calling it high confidence.

Within ``both_agree`` units, issues from different judges are paired by a *heuristic* locus
match on the English span (one normalized span contains the other, or token Jaccard >= 0.5).
``locus_match`` = at least one paired issue; ``dimension_match`` = a paired issue also shares
the MQM dimension. Spans are model-quoted text, so a failed pairing does not prove the judges
disagree about the error.

Usage:
    python merge_mqm_issues.py \\
        --translation gpt61sol opus=mqm_opus_on_gpt61sol.jsonl gemini=mqm_gemini_on_gpt61sol.jsonl \\
        --translation gemini31 opus=mqm_opus_on_gemini.jsonl \\
        --out-dir 04_translation_work/ab/antiquitates_ch2/mqm/merged
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

_SEV_RANK = {"critical": 4, "major": 3, "minor": 2, "neutral": 1}


def _tokens(span: str) -> set[str]:
    return set(re.findall(r"\w+", (span or "").lower()))


def spans_match(a: str, b: str) -> bool:
    """Heuristic locus match between two English spans."""
    ta, tb = _tokens(a), _tokens(b)
    if not ta or not tb:
        return False
    na, nb = " ".join(re.findall(r"\w+", a.lower())), " ".join(re.findall(r"\w+", b.lower()))
    if na in nb or nb in na:
        return True
    return len(ta & tb) / len(ta | tb) >= 0.5


def _load(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            out[r["segment_id"]] = r
    return out


def _max_sev(issues: list[dict]) -> str:
    return max((i.get("severity", "") for i in issues), key=lambda s: _SEV_RANK.get(s, 0), default="")


def merge_translation(judges: dict[str, dict[str, dict]]) -> list[dict]:
    """Return one merged record per segment_id (union over judges), in first-judge order."""
    order: list[str] = []
    for recs in judges.values():
        for sid in recs:
            if sid not in order:
                order.append(sid)
    merged = []
    for sid in order:
        per: dict[str, dict] = {}
        unscored = []
        for name, recs in judges.items():
            r = recs.get(sid)
            if r is None or r.get("n_issues") is None:
                unscored.append(name)
                continue
            per[name] = r
        flagged = [n for n, r in per.items() if r["n_issues"] > 0]
        if unscored:
            tier = "unscored"
        elif len(flagged) == len(judges) and len(judges) > 1:
            tier = "both_agree"
        elif flagged:
            tier = "single_judge"
        else:
            tier = "clean"
        locus = dim = None
        if tier == "both_agree":
            locus = dim = False
            for (na, ra), (nb, rb) in itertools.combinations(per.items(), 2):
                for ia in ra["issues"]:
                    for ib in rb["issues"]:
                        if spans_match(ia.get("span", ""), ib.get("span", "")):
                            locus = True
                            if (ia.get("dimension") or "").lower() == (ib.get("dimension") or "").lower():
                                dim = True
        merged.append({
            "segment_id": sid,
            "tier": tier,
            "flagged_by": flagged,
            "unscored_by": unscored,
            "locus_match": locus,
            "dimension_match": dim,
            "max_severity": _max_sev([i for r in per.values() for i in (r["issues"] or [])]),
            "issues": {n: r["issues"] for n, r in per.items() if r["n_issues"] > 0},
            "scores": {n: r.get("score") for n, r in per.items()},
        })
    return merged


def _summary(label: str, judges: list[str], merged: list[dict]) -> str:
    c = Counter(m["tier"] for m in merged)
    lines = [f"## {label}  (judges: {', '.join(judges)}; units: {len(merged)})", ""]
    if len(judges) < 2:
        lines.append("Single judge: agreement is not measurable; `single_judge` = flagged by the only judge.")
        lines.append("")
    for t in ("both_agree", "single_judge", "clean", "unscored"):
        lines.append(f"- {t}: {c.get(t, 0)}")
    if len(judges) > 1:
        for j in judges:
            only = sum(1 for m in merged if m["tier"] == "single_judge" and m["flagged_by"] == [j])
            lines.append(f"  - flagged by {j} only: {only}")
        ba = [m for m in merged if m["tier"] == "both_agree"]
        if ba:
            lines.append(f"- of {len(ba)} both_agree units: locus_match {sum(bool(m['locus_match']) for m in ba)}, "
                         f"locus+dimension match {sum(bool(m['dimension_match']) for m in ba)} (heuristic span pairing)")
    sev = Counter(m["max_severity"] for m in merged if m["tier"] in ("both_agree", "single_judge"))
    lines.append(f"- max severity among flagged units: {dict(sev)}")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--translation", nargs="+", action="append", required=True,
                    metavar="LABEL judge=path",
                    help="translation label followed by one or more judge=path pairs")
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args(argv)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    report = ["# MQM issue-list merge (read-only analysis of existing judge runs)", "",
              "Units are tiered by how many judges flagged them. Provisional: one run per judge, no human key.", ""]
    for spec in args.translation:
        label, pairs = spec[0], spec[1:]
        judges = {}
        for p in pairs:
            name, _, path = p.partition("=")
            judges[name] = _load(Path(path))
        merged = merge_translation(judges)
        out = args.out_dir / f"merged_{label}.jsonl"
        out.write_text("".join(json.dumps(m, ensure_ascii=False) + "\n" for m in merged), encoding="utf-8", newline="\n")
        report.append(_summary(label, list(judges), merged))
    (args.out_dir / "merge_report.md").write_text("\n".join(report), encoding="utf-8", newline="\n")
    print("\n".join(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
