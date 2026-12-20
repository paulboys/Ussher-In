"""Tests for capture_layout.py reply validation and annotation writing (no network)."""
import json
import sys
from pathlib import Path

import pytest

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import capture_layout as cl  # noqa: E402


def line(lid, **kw):
    d = {"line_id": lid, "block": "prose", "para_start": False, "centered": False,
         "indent_left": "none", "indent_right": "none", "smaller_type": False}
    d.update(kw)
    return d


def reply(*lines, note=""):
    return json.dumps({"lines": list(lines), "page_note": note})


def test_valid_reply_parses_and_keeps_note():
    out, note = cl.parse_reply(reply(line("a"), line("b", block="verse", indent_left="small"),
                                     note="verse"), ["a", "b"])
    assert out["b"]["block"] == "verse" and out["b"]["indent_left"] == "small" and note == "verse"


def test_code_fence_tolerated():
    assert cl.parse_reply("```json\n" + reply(line("a")) + "\n```", ["a"])[0]


@pytest.mark.parametrize("bad, msg", [
    (reply(line("a")), "missing"),                                   # line dropped
    (reply(line("b"), line("a")), "order_ok=True"),                  # reordered
    (reply(line("a"), line("b", block="poem")), "bad block"),
    (reply(line("a"), line("b", indent_left="huge")), "bad indent_left"),
    (reply(line("a"), line("b", centered="yes")), "not a bool"),
])
def test_invalid_replies_rejected(bad, msg):
    with pytest.raises(ValueError, match=msg):
        cl.parse_reply(bad, ["a", "b"])


def test_apply_writes_proposed_and_never_overwrites_confirmed(tmp_path, monkeypatch):
    monkeypatch.setattr(cl, "ANN_DIR", tmp_path)
    ann = {"page_id": "p9999", "regions": {"body": [
        {"line_id": "p9999_body_l0001", "text_gold": "x"},
        {"line_id": "p9999_body_l0002", "text_gold": "y",
         "layout": {"block": "verse"}, "layout_status": "confirmed"},
    ]}}
    (tmp_path / "page_p9999.json").write_text(json.dumps(ann), encoding="utf-8")
    lay = {"p9999_body_l0001": line("x", block="heading"), "p9999_body_l0002": line("y")}
    assert cl.apply_to_annotation("p9999", lay, "m") == (1, 1)
    saved = json.loads((tmp_path / "page_p9999.json").read_text(encoding="utf-8"))
    b = saved["regions"]["body"]
    assert b[0]["layout_status"] == "proposed" and b[0]["text_gold"] == "x"
    assert b[1]["layout"] == {"block": "verse"}            # confirmed untouched
    assert saved["meta"]["layout_capture"]["model"] == "m"


def test_typography_reply_validation():
    ok = json.dumps({"lines": [{"id": "a", "punct_diffs": [{"print": "x", "issue": "missing", "char": '"'}]},
                               {"id": "b"}], "page_note": ""})
    out, _ = cl.parse_typo_reply(ok, ["a", "b"])
    assert out["a"]["punct_diffs"][0]["char"] == '"' and out["b"]["italic_spans"] == []
    with pytest.raises(ValueError, match="id mismatch"):
        cl.parse_typo_reply(ok, ["a", "b", "c"])
    with pytest.raises(ValueError, match="not a list"):
        cl.parse_typo_reply(json.dumps({"lines": [{"id": "a", "italic_spans": "x"}]}), ["a"])
