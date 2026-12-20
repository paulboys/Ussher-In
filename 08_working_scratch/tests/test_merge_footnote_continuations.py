"""Tests for the one-time footnote continuation merge fix-up."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "08_working_scratch" / "phase3b" / "scripts"))

import merge_footnote_continuations as mfc  # noqa: E402


def _page(pid, marg, body_n=3, locked=False, catchword=None):
    """marg: list of (marker, text, footnote_index_or_None) in printed order."""
    lines, fns = [], []
    for i, (marker, text) in enumerate(marg, start=1):
        lines.append({"line_id": f"{pid}_marginalia_l{i:04d}", "seq": i, "marker_id": marker,
                      "text_gold": text, "region": "marginalia"})
    n = 0
    body = [{"line_id": f"{pid}_body_l{i:04d}", "seq": i, "text_gold": "x", "markers": []}
            for i in range(1, body_n + 1)]
    anchored = 0
    for ln in lines:  # seeder behaviour: every line becomes its own footnote
        n += 1
        has_marker = bool(ln["marker_id"])
        fn = {"footnote_id": f"{pid}_fn_{n:03d}", "marker_number": n, "seq": n,
              "marker_id": ln["marker_id"], "body_line_id": "",
              "text_gold": ln["text_gold"], "text_ocr_original": ln["text_gold"],
              "source_marginalia_line_ids": [ln["line_id"]], "review_status": "draft", "notes": ""}
        if has_marker:
            anchored += 1
            fn["body_line_id"] = body[min(anchored, body_n) - 1]["line_id"]
        fns.append(fn)
    return {"page_id": pid, "edition": mfc.EDITION, "meta": {"review_status": "locked" if locked else "draft"},
            "regions": {"header": [], "body": body, "marginalia": lines,
                        "catchword": catchword or []}, "footnotes": fns}


def _run(pages, only):
    order = list(pages)
    report = {"pages": [], "cross_page": [], "flags": []}
    changed = set()
    for pid in only:
        mfc.process_page(pid, pages, order, report, changed)
    for pid in changed:
        mfc.renumber(pages[pid])
    return report, changed


def test_continuation_lines_merge_into_preceding_marked_footnote():
    pages = {"p0001": _page("p0001", [("i", "A one"), ("", "A two"), ("", "A three"),
                                       ("k", "B one"), ("l", "C"), ("m", "D one"), ("", "D two")])}
    _run(pages, ["p0001"])
    fns = pages["p0001"]["footnotes"]
    assert [f["marker_id"] for f in fns] == ["i", "k", "l", "m"]
    assert fns[0]["text_gold"] == "A one\nA two\nA three"
    assert fns[0]["text_ocr_original"] == "A one\nA two\nA three"
    assert fns[3]["text_gold"] == "D one\nD two"
    assert len(fns[0]["source_marginalia_line_ids"]) == 3
    assert [f["marker_number"] for f in fns] == [1, 2, 3, 4]


def test_idempotent():
    pages = {"p0001": _page("p0001", [("i", "A"), ("", "A2")])}
    _run(pages, ["p0001"])
    snap = repr(pages)
    report, changed = _run(pages, ["p0001"])
    assert repr(pages) == snap and not changed


def test_locked_page_and_locked_footnote_untouched():
    locked = {"p0001": _page("p0001", [("i", "A"), ("", "A2")], locked=True)}
    _, changed = _run(locked, ["p0001"])
    assert not changed and len(locked["p0001"]["footnotes"]) == 2
    pages = {"p0001": _page("p0001", [("i", "A"), ("", "A2")])}
    pages["p0001"]["footnotes"][0]["review_status"] = "locked"
    _run(pages, ["p0001"])
    assert len(pages["p0001"]["footnotes"]) == 2  # left, and flagged


def test_signature_orphan_dropped_and_folded_into_catchword():
    cw = [{"line_id": "p0002_catchword_l0001", "text_gold": "H", "seq": 1}]
    pages = {"p0002": _page("p0002", [("i", "A"), ("", "VOL. V.")], catchword=cw)}
    _run(pages, ["p0002"])
    assert [f["text_gold"] for f in pages["p0002"]["footnotes"]] == ["A"]
    assert pages["p0002"]["regions"]["catchword"][0]["text_gold"] == "VOL. V. H"


def test_cross_page_leading_lines_append_to_previous_pages_last_footnote():
    pages = {
        "p0001": _page("p0001", [("a", "first"), ("m", "ends annotan-")]),
        "p0002": _page("p0002", [("", "tur in Britannia"), ("", "primatem."), ("n", "Next")]),
    }
    report, changed = _run(pages, ["p0001", "p0002"])
    prev = pages["p0001"]["footnotes"]
    assert prev[1]["text_gold"] == "ends annotan-\ntur in Britannia\nprimatem."
    assert [f["marker_id"] for f in pages["p0002"]["footnotes"]] == ["n"]
    assert changed == {"p0001", "p0002"}
    assert report["cross_page"][0]["into"] == "p0001"


def test_cross_page_falls_back_when_previous_page_locked():
    pages = {
        "p0001": _page("p0001", [("a", "first"), ("m", "ends")], locked=True),
        "p0002": _page("p0002", [("", "tur"), ("", "primatem."), ("n", "Next")]),
    }
    _run(pages, ["p0002"])
    lead = [f for f in pages["p0002"]["footnotes"] if not f["marker_id"]]
    assert len(lead) == 1 and lead[0]["text_gold"] == "tur\nprimatem."
    assert pages["p0001"]["footnotes"][1]["text_gold"] == "ends"
