"""Annotation-UI endpoints for brace diagrams (isolated copy of the diagrams dir)."""
import copy
import importlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture()
def client(tmp_path):
    cwd = os.getcwd()
    os.chdir(tempfile.gettempdir())   # annotation_ui opens its log file relative to cwd
    try:
        sys.path.insert(0, str(ROOT / "08_working_scratch" / "phase3b" / "scripts"))
        ui = importlib.import_module("annotation_ui")
    finally:
        os.chdir(cwd)
    src = ROOT / "08_working_scratch" / "phase3b" / "diagrams" / "diagram_p0472-p0474.json"
    shutil.copy(src, tmp_path / src.name)
    ui.DIAGRAMS_DIR = tmp_path
    return ui.app.test_client(), tmp_path


def test_get_by_page(client):
    c, _ = client
    for pid, n in (("p0472", 1), ("p0474", 1), ("p0475", 0), ("p0100", 0)):
        assert len(c.get(f"/api/diagrams/{pid}").get_json()["diagrams"]) == n
    assert c.get("/api/diagrams/bad").status_code == 400


def test_save_logs_text_edit_and_structure(client):
    c, d = client
    doc = c.get("/api/diagrams/p0474").get_json()["diagrams"][0]
    assert c.post("/api/diagram/dg1", json=doc).get_json()["edits_recorded"] == 0
    new = copy.deepcopy(doc)
    new["root"]["children"][0]["text"] = "Jutia; possederunt (edited)"
    del new["root"]["children"][2]["children"][0]
    r = c.post("/api/diagram/dg1", json=new).get_json()
    assert r["ok"] and r["edits_recorded"] >= 2
    log = [json.loads(l) for l in (d / "diagram_p0472-p0474.edits.jsonl").read_text(encoding="utf-8").splitlines()]
    assert {e["field"] for e in log} >= {"text", "_deleted"}
    assert json.loads((d / "diagram_p0472-p0474.json").read_text(encoding="utf-8"))["root"]["children"][0]["text"].endswith("(edited)")


def test_save_rejects_bad_documents(client):
    c, _ = client
    doc = c.get("/api/diagrams/p0474").get_json()["diagrams"][0]
    dup = copy.deepcopy(doc)
    dup["root"]["children"][0]["node_id"] = dup["root"]["node_id"]
    assert c.post("/api/diagram/dg1", json=dup).status_code == 400
    ren = copy.deepcopy(doc)
    ren["diagram_id"] = "other"
    assert c.post("/api/diagram/dg1", json=ren).status_code == 400
    assert c.post("/api/diagram/nope", json=doc).status_code == 404
