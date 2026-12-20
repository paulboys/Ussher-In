"""Formal OCR character-error-rate (CER) over the human-locked corpus.

Computes CER the standard ASR/OCR way used in the MT/speech literature
(jiwer, HuggingFace `evaluate`, torchmetrics `CharErrorRate`):

    CER = (S + D + I) / N
        = sum_i Levenshtein(hyp_i, ref_i)  /  sum_i len(ref_i)

where S/D/I are substitutions, deletions, insertions from the optimal
Levenshtein alignment, and N is the number of reference (gold) characters.
The score is **micro-averaged** over lines in a region — total edit distance
divided by total reference length — NOT the mean of per-line CERs (a
short-line-dominated statistic the literature avoids). Character accuracy is
reported as its complement, 1 - CER (which can go negative under heavy
insertion; noted where relevant).

Explicit, documented choices (so the number is reproducible and defensible):
  * Reference = human-locked ``text_gold``; hypothesis = raw ``text_ocr_original``.
    Only lines with ``review_status == "locked"`` are scored.
  * Edit distance: uniform-cost Levenshtein (insert=delete=substitute=1) via
    ``rapidfuzz.distance.Levenshtein`` (exact, not a similarity heuristic).
  * Unicode: both sides normalized to NFC before comparison. NFC collapses only
    *canonical* equivalence (e.g. precomposed vs combining diacritics), which a
    reader treats as identical; it does NOT decompose the ligatures the
    paleography contract preserves (æ, œ, ﬀﬁﬂ are left intact). No case-folding,
    no whitespace collapse, no punctuation stripping — this is a glyph-fidelity
    metric.
  * Aggregation is per region (body / header / footnote). Body running Latin is
    the headline figure; footnotes carry a known segmentation artifact (the OCR
    emits one entry per physical line while the gold merges wrapped notes), so
    the footnote row is reported two ways: naive (gold-merged) and
    prefix-aligned (hyp vs the matching gold prefix), matching the evidence
    inventory's treatment. (That artifact applies to footnotes hand-merged
    before the converter merged wrapped notes itself; footnotes merged by
    pilot_to_phase3b.py / merge_footnote_continuations.py carry the joined OCR
    text in ``text_ocr_original``, so the naive row is exact for them.)

Usage:
    python ocr_cer.py                 # scores the default annotations dir
    python ocr_cer.py --annotations DIR --out-prefix PATH
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import unicodedata
from dataclasses import dataclass, field
from typing import Iterable

from rapidfuzz.distance import Levenshtein

DEFAULT_ANNOTATIONS = os.path.join(
    os.path.dirname(__file__), "..", "phase3b", "annotations"
)


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s or "")


@dataclass
class RegionScore:
    region: str
    n_lines: int = 0
    n_ref_chars: int = 0
    total_edits: int = 0
    n_exact: int = 0
    _basis: str = "gold (line-to-line)"

    def add(self, hyp: str, ref: str) -> None:
        hyp, ref = nfc(hyp), nfc(ref)
        if not ref:
            return
        self.n_lines += 1
        self.n_ref_chars += len(ref)
        self.total_edits += Levenshtein.distance(hyp, ref)
        if hyp == ref:
            self.n_exact += 1

    @property
    def cer(self) -> float:
        return self.total_edits / self.n_ref_chars if self.n_ref_chars else 0.0

    @property
    def char_accuracy(self) -> float:
        return 1.0 - self.cer

    @property
    def exact_rate(self) -> float:
        return self.n_exact / self.n_lines if self.n_lines else 0.0

    def as_dict(self) -> dict:
        return {
            "region": self.region,
            "basis": self._basis,
            "n_lines": self.n_lines,
            "n_ref_chars": self.n_ref_chars,
            "total_edits": self.total_edits,
            "cer": round(self.cer, 6),
            "char_accuracy": round(self.char_accuracy, 6),
            "n_exact": self.n_exact,
            "exact_rate": round(self.exact_rate, 6),
        }


def _locked(item: dict) -> bool:
    return item.get("review_status") == "locked"


def score_corpus(annotation_files: Iterable[str]) -> dict:
    body = RegionScore("body")
    header = RegionScore("header")
    fn_naive = RegionScore("footnote", _basis="gold merged (naive whole-note)")
    fn_prefix = RegionScore("footnote", _basis="prefix-aligned (hyp vs gold[:len(hyp)])")
    n_pages = 0

    for path in sorted(annotation_files):
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh)
        n_pages += 1
        regions = d.get("regions", {})
        for it in regions.get("body", []):
            if _locked(it):
                body.add(it.get("text_ocr_original", ""), it.get("text_gold", ""))
        for it in regions.get("header", []):
            if _locked(it):
                header.add(it.get("text_ocr_original", ""), it.get("text_gold", ""))
        for fn in d.get("footnotes", []):
            if not _locked(fn):
                continue
            hyp = fn.get("text_ocr_original", "") or ""
            ref = fn.get("text_gold", "") or ""
            fn_naive.add(hyp, ref)
            # prefix-aligned glyph accuracy: the OCR emitted only the first
            # physical line, so compare it against the matching gold prefix.
            ref_prefix = nfc(ref)[: len(nfc(hyp))]
            fn_prefix.add(hyp, ref_prefix)

    return {
        "n_pages": n_pages,
        "method": {
            "definition": "CER = sum(Levenshtein(hyp,ref)) / sum(len(ref)), micro-averaged",
            "edit_distance": "uniform-cost Levenshtein (rapidfuzz.distance.Levenshtein)",
            "unicode": "NFC on both sides; no case-fold, no whitespace collapse",
            "reference": "human-locked text_gold; hypothesis raw text_ocr_original; review_status==locked only",
        },
        "regions": {
            "body": body.as_dict(),
            "header": header.as_dict(),
            "footnote_naive": fn_naive.as_dict(),
            "footnote_prefix_aligned": fn_prefix.as_dict(),
        },
    }


def _fmt_pct(x: float) -> str:
    return f"{x * 100:.2f}%"


def render_markdown(result: dict) -> str:
    m = result["method"]
    lines = [
        "# OCR character-error-rate (formal recomputation)",
        "",
        f"Pages scored: **{result['n_pages']}**. "
        f"Definition: `{m['definition']}`.",
        f"Edit distance: {m['edit_distance']}. Unicode: {m['unicode']}. "
        f"Reference: {m['reference']}.",
        "",
        "| Region | Basis | CER | Char accuracy | Lines exact | n lines | ref chars |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    order = ["body", "header", "footnote_naive", "footnote_prefix_aligned"]
    for key in order:
        r = result["regions"][key]
        exact = _fmt_pct(r["exact_rate"]) if r["n_exact"] or key in ("body", "header") else "—"
        lines.append(
            f"| {r['region']} | {r['basis']} | {_fmt_pct(r['cer'])} | "
            f"{_fmt_pct(r['char_accuracy'])} | {exact} "
            f"({r['n_exact']}/{r['n_lines']}) | {r['n_lines']} | {r['n_ref_chars']} |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--annotations", default=DEFAULT_ANNOTATIONS)
    ap.add_argument(
        "--out-prefix",
        default=os.path.join(os.path.dirname(__file__), "..", "phase3b", "ocr_cer_report"),
    )
    args = ap.parse_args()

    files = glob.glob(os.path.join(args.annotations, "page_p*.json"))
    result = score_corpus(files)

    json_path = os.path.abspath(args.out_prefix + ".json")
    md_path = os.path.abspath(args.out_prefix + ".md")
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=2)
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(render_markdown(result))

    # Console-safe summary (ASCII only).
    b = result["regions"]["body"]
    print("pages:", result["n_pages"])
    print(
        "BODY  CER=%.4f%%  char_acc=%.4f%%  lines_exact=%.2f%% (%d/%d)  ref_chars=%d"
        % (
            b["cer"] * 100,
            b["char_accuracy"] * 100,
            b["exact_rate"] * 100,
            b["n_exact"],
            b["n_lines"],
            b["n_ref_chars"],
        )
    )
    h = result["regions"]["header"]
    print("HEADER CER=%.4f%%  char_acc=%.4f%%  n=%d" % (h["cer"] * 100, h["char_accuracy"] * 100, h["n_lines"]))
    fn = result["regions"]["footnote_naive"]
    fp = result["regions"]["footnote_prefix_aligned"]
    print("FN naive  CER=%.4f%%  n=%d" % (fn["cer"] * 100, fn["n_lines"]))
    print("FN prefix CER=%.4f%%  char_acc=%.4f%%  n=%d" % (fp["cer"] * 100, fp["char_accuracy"] * 100, fp["n_lines"]))
    print("wrote:", json_path)
    print("wrote:", md_path)


if __name__ == "__main__":
    main()
