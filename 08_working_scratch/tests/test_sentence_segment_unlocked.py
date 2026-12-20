"""An unlocked body line must not drop out of a translation without notice.

Segmentation takes locked lines only. In chapter 1, ``p0034_body_l0024`` was
left in draft and vanished from the Latin and the English.
"""
from __future__ import annotations

import json

import sentence_segment as seg
import translate_sentences as ts


def _line(n: int, text: str, status: str = "locked") -> dict:
    return {"line_id": f"p0034_body_l{n:04d}", "page_id": "p0034", "seq": n,
            "text_gold": text, "review_status": status, "markers": []}


def test_flags_draft_and_reviewed_lines_with_text():
    body = [_line(1, "Et quidem Britan-"),
            _line(2, "nos Christi fidem", "draft"),
            _line(3, "glaciali frigore.", "reviewed")]
    found = seg.find_unlocked_lines([("p0034", body)])
    assert [ln["line_id"] for ln in found] == ["p0034_body_l0002", "p0034_body_l0003"]


def test_ignores_locked_and_empty_lines():
    body = [_line(1, "Locked."), _line(2, "   ", "draft"), _line(3, "", "draft")]
    assert seg.find_unlocked_lines([("p0034", body)]) == []


def _setup(tmp_path, monkeypatch, body):
    page = tmp_path / "page_p0034.json"
    page.write_text(json.dumps({
        "page_id": "p0034",
        "regions": {"body": body},
        "footnotes": [{"footnote_id": "p0034_fn_001",
                       "body_line_id": "p0034_body_l0002", "text_gold": "cap. 1."}],
    }), encoding="utf-8")
    monkeypatch.setattr(ts, "_iter_page_ids", lambda part, start, end: ["p0034"])
    monkeypatch.setattr(ts, "load_page_body", lambda part, pid: body)
    monkeypatch.setattr(ts, "_resolve_page_path", lambda part, pid: page)
    monkeypatch.setattr(ts, "ARTIFACTS_DIR", tmp_path / "out")
    monkeypatch.setattr(ts, "_OUTPUT_NAME", ts._OUTPUT_NAME)


_ARGS = ["--start-page", "34", "--end-page", "34", "--cross-page", "--dry-run"]


def test_translate_refuses_and_names_the_line(tmp_path, monkeypatch, capsys):
    _setup(tmp_path, monkeypatch,
           [_line(1, "Britan-"), _line(2, "nos Christi fidem.", "draft")])
    assert ts.main(_ARGS) == 2
    err = capsys.readouterr().err
    assert "p0034_body_l0002" in err
    assert "p0034_fn_001" in err
    assert not (tmp_path / "out").exists()


def test_translate_allow_unlocked_proceeds_and_logs(tmp_path, monkeypatch, capsys):
    _setup(tmp_path, monkeypatch,
           [_line(1, "Britan-"), _line(2, "nos Christi fidem.", "draft")])
    assert ts.main(_ARGS + ["--allow-unlocked"]) == 0
    assert "p0034_body_l0002" in capsys.readouterr().err
    log = next((tmp_path / "out" / "part1" / ".logs").glob("*.json"))
    assert json.loads(log.read_text(encoding="utf-8"))["skipped_unlocked_lines"] == [
        "p0034_body_l0002"]


def test_translate_runs_when_every_line_is_locked(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch,
           [_line(1, "Britan-"), _line(2, "nos Christi fidem.")])
    assert ts.main(_ARGS) == 0
