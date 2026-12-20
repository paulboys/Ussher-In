"""Annotation UI: a page from one PDF must never overwrite another PDF's page file.

Part 2 pages live in annotations/part2/. Other PDFs without their own folder
share Part 1's page_pNNNN.json names, so the overwrite guard still applies.
"""
import importlib
import json
import os
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PART1 = "JamesUssher_Britannicarum ecclesiarum antiquitates_Part1.pdf"
PART2 = "JamesUssher_Britannicarum ecclesiarum antiquitates_Part2.pdf"
OTHER = "Britannicarum ecclesiarum antiquitates_1639.pdf"


def _payload(source_pdf: str, text: str = "Part 1 text") -> dict:
    return {
        "page_id": "p0299",
        "page_num": 299,
        "source_pdf": source_pdf,
        "edition": "1847_elrington_todd",
        "meta": {"review_status": "draft"},
        "regions": {"header": [], "body": [{"line_id": "p0299_b001", "text_gold": text}],
                    "marginalia": [], "catchword": []},
        "footnotes": [],
    }


@pytest.fixture()
def ui(tmp_path, monkeypatch):
    cwd = os.getcwd()
    os.chdir(tempfile.gettempdir())   # annotation_ui opens its log file relative to cwd
    try:
        sys.path.insert(0, str(ROOT / "08_working_scratch" / "phase3b" / "scripts"))
        mod = importlib.import_module("annotation_ui")
    finally:
        os.chdir(cwd)
    ann = tmp_path / "annotations"
    pdfs = tmp_path / "pdfs"
    ann.mkdir()
    pdfs.mkdir()
    for name in (PART1, PART2, OTHER):
        (pdfs / name).write_bytes(b"%PDF-1.4\n")
    (ann / "page_p0299.json").write_text(
        json.dumps(_payload(f"00_source_pdf/{PART1}")), encoding="utf-8")
    monkeypatch.setattr(mod, "ANNOTATIONS_DIR", ann)
    monkeypatch.setattr(mod, "SOURCE_PDF_DIR", pdfs)
    started = []
    monkeypatch.setattr(mod, "_run_ocr_job", lambda *a, **k: started.append(a))
    return mod, ann, started


def test_pdf_basename(ui):
    mod, _, _ = ui
    assert mod._pdf_basename(f"00_source_pdf/{PART1}") == PART1
    assert mod._pdf_basename(f"C:\\x\\{PART1}") == PART1
    assert mod._pdf_basename(None) == ""


def test_save_refuses_page_from_other_pdf(ui):
    mod, ann, _ = ui
    before = (ann / "page_p0299.json").read_text(encoding="utf-8")
    r = mod.app.test_client().post("/api/page/p0299", json=_payload(PART2, "Part 2 text"))
    assert r.status_code == 409
    assert PART1 in r.get_json()["errors"][0]
    assert (ann / "page_p0299.json").read_text(encoding="utf-8") == before
    assert not (ann / "page_p0299.edits.jsonl").exists()


def test_save_same_pdf_other_path_form_still_works(ui):
    mod, ann, _ = ui
    r = mod.app.test_client().post("/api/page/p0299", json=_payload(PART1, "edited"))
    assert r.status_code == 200, r.get_json()
    saved = json.loads((ann / "page_p0299.json").read_text(encoding="utf-8"))
    assert saved["regions"]["body"][0]["text_gold"] == "edited"


def test_ocr_refuses_page_from_other_pdf_even_with_overwrite(ui):
    mod, ann, started = ui
    before = (ann / "page_p0299.json").read_text(encoding="utf-8")
    r = mod.app.test_client().post("/api/ocr/start", json={
        "pdf": OTHER, "page": 299, "part": "part1",
        "edition": "1847_elrington_todd", "overwrite": True})
    assert r.status_code == 409
    assert PART1 in r.get_json()["error"]
    assert started == []
    assert (ann / "page_p0299.json").read_text(encoding="utf-8") == before


def test_ocr_same_pdf_still_asks_before_overwrite(ui):
    mod, _, started = ui
    r = mod.app.test_client().post("/api/ocr/start", json={
        "pdf": PART1, "page": 299, "part": "part1",
        "edition": "1847_elrington_todd", "overwrite": False})
    assert r.status_code == 409
    assert r.get_json()["error"] == "annotation_exists"
    assert started == []


Q2 = "?edition=1847_elrington_todd&part=part2"


def test_part2_ocr_starts_and_targets_its_own_folder(ui):
    mod, ann, started = ui
    r = mod.app.test_client().post("/api/ocr/start", json={
        "pdf": PART2, "page": 299, "part": "part2",
        "edition": "1847_elrington_todd", "overwrite": False})
    assert r.status_code == 202, r.get_json()
    assert mod._annotation_path("p0299", mod._corpus_for("1847_elrington_todd", "part2")) == (
        ann / "part2" / "page_p0299.json")
    assert mod._annotation_path("p0299", mod._corpus_for("1847_elrington_todd", "part1")) == (
        ann / "page_p0299.json")


def test_part2_load_save_and_list_are_separate_from_part1(ui):
    mod, ann, _ = ui
    (ann / "part2").mkdir()
    (ann / "part2" / "page_p0299.json").write_text(
        json.dumps(_payload(f"00_source_pdf/{PART2}", "Part 2 text")), encoding="utf-8")
    (ann / "page_p0300.json").write_text(json.dumps(_payload(PART1)), encoding="utf-8")
    before = (ann / "page_p0299.json").read_bytes()
    c = mod.app.test_client()
    assert c.get("/api/pages" + Q2).get_json()["pages"] == ["p0299"]
    assert c.get("/api/pages?edition=1847_elrington_todd").get_json()["pages"] == ["p0299", "p0300"]
    got = c.get("/api/page/p0299" + Q2).get_json()
    assert got["regions"]["body"][0]["text_gold"] == "Part 2 text"
    got["regions"]["body"][0]["text_gold"] = "edited"
    assert c.post("/api/page/p0299" + Q2, json=got).status_code == 200
    assert (ann / "part2" / "page_p0299.edits.jsonl").exists()
    assert not (ann / "page_p0299.edits.jsonl").exists()
    assert (ann / "page_p0299.json").read_bytes() == before


def test_part1_diagram_not_shown_on_part2_page(ui, tmp_path, monkeypatch):
    mod, _, _ = ui
    d = tmp_path / "diagrams"
    d.mkdir()
    (d / "diagram_p0472.json").write_text(
        json.dumps({"diagram_id": "d1", "pages": ["p0472"]}), encoding="utf-8")
    monkeypatch.setattr(mod, "DIAGRAMS_DIR", d)
    c = mod.app.test_client()
    assert len(c.get("/api/diagrams/p0472").get_json()["diagrams"]) == 1
    assert c.get("/api/diagrams/p0472" + Q2).get_json()["diagrams"] == []
