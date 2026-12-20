"""Brace-diagram support: diagram_io, segmenter exclusion, translate_diagrams, exporter spreads."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import diagram_io as dio                      # noqa: E402
import export_latex_facing as exl             # noqa: E402
import sentence_segment as ss                 # noqa: E402
import translate_diagrams as tdg              # noqa: E402

TREE = {"diagram_id": "t1", "pages": ["p0001", "p0002"], "root": {
    "node_id": "n1", "text": "Root &", "line_ids": ["a"], "children": [
        {"node_id": "n2", "text": "Left", "line_ids": ["b"], "children": [
            {"node_id": "n3", "text": "x_1", "line_ids": ["c"]},
            {"node_id": "n4", "text": "y", "line_ids": ["d"]}]},
        {"node_id": "n5", "text": "Right", "line_ids": ["e"]}]}}


def test_walk_ids_lines_paths():
    assert dio.node_ids(TREE) == ["n1", "n2", "n3", "n4", "n5"]
    assert dio.diagram_line_ids([TREE]) == set("abcde")
    assert [[n["node_id"] for n in p] for p in dio.reading_paths(TREE)] == [
        ["n1", "n2", "n3"], ["n1", "n2", "n4"], ["n1", "n5"]]
    assert dio.validate(TREE) == []


def test_validate_catches_duplicate_and_empty():
    bad = json.loads(json.dumps(TREE))
    bad["root"]["children"][1]["node_id"] = "n3"
    bad["root"]["children"][1]["text"] = " "
    assert len(dio.validate(bad)) == 2


def test_renderers_escape_and_use_english():
    en = {"n1": "Root", "n2": "L", "n3": "x", "n4": "y", "n5": "R"}
    assert "Root \&" in dio.render_latex(TREE)
    tex = dio.render_latex(TREE, en)
    assert "\left\{" in tex and "x\_1" not in tex and "Root" in tex
    assert "x\_1" in dio.render_latex(TREE)
    assert dio.render_markdown(TREE, en).splitlines()[0].startswith("- Root")
    assert "dg-kids" in dio.render_html(TREE, en)


def test_real_diagram_is_consistent_with_annotations():
    dg = dio.load_diagrams()[0]
    assert dio.validate(dg) == []
    ann = Path(dio.DIAGRAMS_DIR).parent / "annotations"
    ids = set()
    for p in dg["pages"]:
        d = json.loads((ann / f"page_{p}.json").read_text(encoding="utf-8"))
        ids |= {x["line_id"] for x in d["regions"]["body"]}
    owned = dio.diagram_line_ids([dg])
    assert owned <= ids
    # nothing on p0473/p0474 is left as running prose
    assert {i for i in ids if i[:5] in ("p0473", "p0474")} <= owned


def test_segmenter_skips_diagram_lines():
    body = ss.load_page_body("part1", "p0473")
    assert body == []
    assert ss.load_page_body("part1", "p0473", exclude_diagram_lines=False)


def test_prompt_lists_every_node_and_resume_record():
    pr = tdg.build_prompt(TREE)
    assert "[n3] x_1" in pr and "Requested node IDs: n1, n2, n3, n4, n5" in pr
    rec = tdg.make_record(TREE, {"n1": "A"}, model="m", timestamp="t")
    assert tdg.latest_english(rec) == {"n1": "A"}
    rec["final_english"] = {"n1": "edited"}
    assert tdg.latest_english(rec) == {"n1": "edited"}
    rec2 = tdg.make_record(TREE, {"n1": "B"}, model="m", timestamp="t2", prior=rec)
    assert len(rec2["translation_history"]) == 2 and rec2["final_english"] == {"n1": "edited"}


def _sp(pid):
    return exl.Spread(page_id=pid, label=pid)


def test_insert_diagram_spreads_position_and_missing_translation():
    dg = dict(TREE, pages=["p0005", "p0006"])
    en = {i: i for i in dio.node_ids(dg)}
    rep = {"warnings": []}
    out = exl.insert_diagram_spreads([_sp("p0004"), _sp("p0005"), _sp("p0007")], [dg], {"t1": en}, 1, 9, rep)
    assert [s.page_id for s in out] == ["p0004", "p0005", "p0005", "p0007"]
    assert out[2].la_raw and out[2].en_raw
    rep2 = {"warnings": []}
    out2 = exl.insert_diagram_spreads([_sp("p0004")], [dg], {}, 1, 9, rep2)
    assert len(out2) == 1 and "no complete translation" in rep2["warnings"][0]
