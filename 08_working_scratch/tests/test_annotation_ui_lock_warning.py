"""Annotation UI: saving a locked page that still holds unlocked text warns."""
import json

from test_annotation_ui_pdf_guard import PART1, _payload, ui  # noqa: F401


def _locked_page(line_status: str, footnote_status: str = "locked") -> dict:
    p = _payload(f"00_source_pdf/{PART1}")
    p["meta"]["review_status"] = "locked"
    p["regions"]["body"] = [
        {"line_id": "p0299_b001", "text_gold": "one", "review_status": "locked"},
        {"line_id": "p0299_b002", "text_gold": "two", "review_status": line_status},
        {"line_id": "p0299_b003", "text_gold": "", "review_status": "draft"},
    ]
    p["footnotes"] = [{"footnote_id": "p0299_fn_001", "text_gold": "cap. 1.",
                       "kind": "citation", "review_status": footnote_status}]
    return p


def _save(mod, payload):
    r = mod.app.test_client().post("/api/page/p0299", json=payload)
    assert r.status_code == 200, r.get_json()
    return r.get_json()


def test_locked_page_with_draft_line_warns_but_saves(ui):  # noqa: F811
    mod, ann, _ = ui
    data = _save(mod, _locked_page("draft"))
    assert data["ok"] is True
    assert data["warnings"] == ["p0299_b002 is draft"]
    saved = json.loads((ann / "page_p0299.json").read_text(encoding="utf-8"))
    assert saved["regions"]["body"][1]["review_status"] == "draft"


def test_locked_page_with_draft_footnote_warns(ui):  # noqa: F811
    mod, _, _ = ui
    data = _save(mod, _locked_page("locked", "reviewed"))
    assert data["warnings"] == ["p0299_fn_001 is reviewed"]


def test_fully_locked_or_draft_page_does_not_warn(ui):  # noqa: F811
    mod, _, _ = ui
    assert _save(mod, _locked_page("locked"))["warnings"] == []
    draft = _locked_page("draft")
    draft["meta"]["review_status"] = "draft"
    assert _save(mod, draft)["warnings"] == []
