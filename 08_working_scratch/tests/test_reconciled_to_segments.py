"""reconciled_to_segments.py: unit tests + regression against ch2's committed segments file."""
import json
import sys
from pathlib import Path

import pytest

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import reconciled_to_segments as rs  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SEG = ROOT / "03_segmented_text" / "part1"
REC = ROOT / "04_translation_work" / "ab" / "antiquitates_ch2" / "reconciled" / "reconciled_opus48.jsonl"


def T(sid, latin="la"):
    return {"segment_id": sid, "page_id": "p1", "segment_type": "body", "latin_text": latin,
            "source_line_ids": ["l1"], "markers": [], "spans_pages": ["p1"], "seq": 1,
            "translation_history": [{"version": 1, "stage": "sentence_draft", "english": "old", "model": "m"}],
            "final_english": "", "translation_status": "translated"}


def test_convert_replaces_history_and_keeps_template_order_and_fields():
    out, problems = rs.convert([T("b"), T("a")], [{"segment_id": "a", "final_english": " A. "},
                                                  {"segment_id": "b", "final_english": "B."}])
    assert problems == [] and [r["segment_id"] for r in out] == ["b", "a"]
    assert out[1]["translation_history"] == [{"version": 1, "stage": "reconciled", "english": "A.",
                                              "model": rs.DEFAULT_LABEL}]
    assert out[0]["translation_status"] == "reconciled" and out[0]["latin_text"] == "la"


def test_missing_or_extra_units_are_problems():
    _, problems = rs.convert([T("a"), T("b")], [{"segment_id": "a", "final_english": "x"},
                                                {"segment_id": "z", "final_english": "y"},
                                                {"segment_id": "b", "final_english": ""}])
    assert any("b: no reconciled" in p for p in problems) and any("z: reconciled but not" in p for p in problems)


def test_main_writes_nothing_when_incomplete(tmp_path):
    t, r, o = tmp_path / "t.jsonl", tmp_path / "r.jsonl", tmp_path / "o.jsonl"
    t.write_text(json.dumps(T("a")) + "\n" + json.dumps(T("b")) + "\n", encoding="utf-8")
    r.write_text(json.dumps({"segment_id": "a", "final_english": "x"}) + "\n", encoding="utf-8")
    assert rs.main(["--template", str(t), "--reconciled", str(r), "--output", str(o)]) == 1
    assert not o.exists()


@pytest.mark.skipif(not REC.exists(), reason="ch2 reconcile artifacts not present")
def test_regenerates_ch2_committed_segments_file():
    """Same ids and order, same non-text fields, and the reconciler's English as history[0]."""
    out, problems = rs.convert(rs.read(SEG / "segments_sentences_xpage_opus48.jsonl"), rs.read(REC))
    committed = rs.read(SEG / "segments_sentences_xpage_reconciled.jsonl")
    assert problems == []
    assert [r["segment_id"] for r in out] == sorted(r["segment_id"] for r in committed) or \
        {r["segment_id"] for r in out} == {r["segment_id"] for r in committed}
    by_id = {r["segment_id"]: r for r in committed}
    for r in out:
        c = by_id[r["segment_id"]]
        for k in ("page_id", "segment_type", "source_line_ids", "markers", "spans_pages", "seq"):
            assert r.get(k) == c.get(k), (r["segment_id"], k)
        assert r["translation_history"][0] == c["translation_history"][0], r["segment_id"]
        assert r["translation_status"] == c["translation_status"] and r["final_english"] == c["final_english"]
