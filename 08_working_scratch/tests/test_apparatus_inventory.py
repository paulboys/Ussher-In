"""Apparatus reference log: inventory of references (apparatus plan, Step 1)."""
from __future__ import annotations

import json

import pytest

import apparatus_inventory as ai
from corpus_phrase_mine import _join_lines


# ---------------------------------------------------------------------------
# Fixture pages
# ---------------------------------------------------------------------------

def _line(pid, n, text, block="prose", status="locked", markers=None):
    return {"line_id": f"{pid}_body_l{n:04d}", "page_id": pid, "seq": n,
            "text_gold": text, "review_status": status,
            "layout": {"block": block}, "markers": markers or []}


def _fn(pid, n, text, kind="citation", anchor="", status="locked"):
    return {"footnote_id": f"{pid}_fn_{n:03d}", "page_id": pid, "kind": kind,
            "text_gold": text, "review_status": status, "body_line_id": anchor}


def _page(pid, body, footnotes=(), header=""):
    return {"page_id": pid,
            "regions": {"body": body, "header": [{"text_gold": header}] if header else []},
            "footnotes": list(footnotes)}


def _write(ann, page):
    (ann / f"page_{page['page_id']}.json").write_text(json.dumps(page, ensure_ascii=False),
                                                      encoding="utf-8")


@pytest.fixture
def ch1(tmp_path, monkeypatch):
    ann = tmp_path / "ann"
    ann.mkdir()
    _write(ann, _page("p0032", [
        _line("p0032", 1, "CAPUT I.", block="heading"),
        _line("p0032", 2, "Sic enim ille: “Neque enim Britan-",
              markers=[{"footnote_id": "p0032_fn_001", "char_offset": 4}]),
        _line("p0032", 3, "nia fertilis,” inquit Porphyrius, “et Scoticæ"),
        _line("p0032", 4, "gentes.” Subdit Eusebius libro secundo"),
        _line("p0032", 5, "linea non clausa", status="draft"),
    ], [
        _fn("p0032", 1, "Ibid. cap. 5.", anchor="p0032_body_l0002"),
        _fn("p0032", 2, "al. Sol.", kind="gloss"),
        _fn("p0032", 3, "Camden. Britann. pag. 47. edit. Londini ann. 1607. Fr. Godwin. cap. 3."),
        _fn("p0032", 4, "Act. cap. 17. ver. 30."),
        _fn("p0032", 5, ""),
        _fn("p0032", 6, "MS. in bibliotheca Cottoniana.", kind="other"),
        _fn("p0032", 7, "lib. 7. Constitutionum apostolicarum, cap. 47."),
    ]))
    _write(ann, _page("p0033", [
        _line("p0033", 1, "Quam variæ linguis,", block="verse"),
        _line("p0033", 2, "habitu tam vestis?", block="verse"),
        _line("p0033", 3, 'Verba hæc sunt; "Tiberius retulit ad senatum." Finis.'),
    ], header="CAP. I. ANTIQUITATES. 12"))
    seg = tmp_path / "seg"
    seg.mkdir()
    units = [
        {"segment_id": "seg_p0032_s0001", "page_id": "p0032",
         "source_line_ids": ["p0032_body_l0001", "p0032_body_l0002", "p0032_body_l0003"]},
        {"segment_id": "seg_p0032_s0002", "page_id": "p0032",
         "source_line_ids": ["p0032_body_l0004", "p0033_body_l0001", "p0033_body_l0002",
                             "p0033_body_l0003"]},
        {"segment_id": "seg_p0032_fn_001", "page_id": "p0032", "segment_type": "footnote"},
    ]
    (seg / ai.SEGMENT_FILES[1]).write_text(
        "\n".join(json.dumps(u) for u in units) + "\n", encoding="utf-8")
    monkeypatch.setitem(ai.CHAPTERS, 1, (32, 33))
    return ann, seg


def _rows(ch1_fixture, chapter=1):
    ann, seg = ch1_fixture
    return ai.chapter_rows(chapter, ann_dir=ann, seg_path=seg / ai.SEGMENT_FILES[chapter])


def _by_id(rows):
    return {r["ref_id"]: r for r in rows}


# ---------------------------------------------------------------------------
# Text helpers
# ---------------------------------------------------------------------------

def test_join_with_offsets_matches_phrase_miner_join():
    lines = [("a", "Neque enim Britan-"), ("b", "nia fertilis,"), ("c", "  "), ("d", "et gentes.")]
    text, spans = ai.join_with_offsets(lines)
    assert text == _join_lines([t for _, t in lines])
    assert [text[s:e] for s, e, _ in spans] == ["Neque enim Britan", "nia fertilis,", "et gentes."]


def test_find_quotes_handles_mixed_and_unbalanced_marks():
    text = '“Interea mansere." Hæc Gildas; “una “duo” tres'
    quotes = ai.find_quotes(text)
    assert [(text[a + 1:b], ok) for a, b, ok in quotes] == [
        ("Interea mansere.", True), ("una ", False), ("duo", True)]


def test_named_editions_stop_after_the_year():
    assert ai.named_editions("pag. 47. edit. Londini ann. 1607. Fr. Godwin.") == [
        "edit. Londini ann. 1607."]
    assert ai.named_editions("Tom. 3. Latin. edit. Paris. ann. 1546. et Basil. ann. 1558.") == [
        "edit. Paris. ann. 1546. et Basil. ann. 1558."]
    assert ai.named_editions("Hist. Anglic. a Molorio edit. lib. 11.") == ["a Molorio edit."]
    assert ai.named_editions("ed. Coteler. tom. 2. pag. 77.") == ["ed. Coteler."]


def test_scripture_and_back_reference_patterns():
    assert ai.is_scripture_reference("2 Tim. cap. 4. ver. 16, 17.")
    assert ai.is_scripture_reference("Psal. 94. ver. 4.")
    assert not ai.is_scripture_reference("Baron. de Martyrolog. Rom. cap. 9.")
    assert not ai.is_scripture_reference("in expositione Psal. 96. op. tom. 4.")
    assert ai.is_back_reference("cap. 72.")
    assert ai.is_back_reference("Id. lib. 4. epigram. 13.")
    assert not ai.is_back_reference("lib. 7. Constitutionum apostolicarum, cap. 47.")


# ---------------------------------------------------------------------------
# Rows of a chapter
# ---------------------------------------------------------------------------

def test_body_rows(ch1):
    rows, warnings = _rows(ch1)
    r = _by_id(rows)
    q1 = r["p0032_body_l0002.q1"]
    assert q1["ussher_citation"] == "Neque enim Britannia fertilis,"
    assert q1["line_ids"] == "p0032_body_l0002 p0032_body_l0003"
    assert q1["segment_id"] == "seg_p0032_s0001"
    assert q1["et_vol_page"] == "11"          # no header number: inferred from p0033
    q2 = r["p0032_body_l0003.q1"]
    assert q2["ussher_citation"] == "et Scoticæ gentes."
    assert "may continue the previous quotation" in q2["prefill"]
    assert "inquit Porphyrius," in q2["prefill"]
    assert r["p0033_body_l0003.q1"]["ussher_citation"] == "Tiberius retulit ad senatum."
    assert r["p0033_body_l0003.q1"]["et_vol_page"] == "12"
    verse = r["p0033_body_l0001.v"]
    assert verse["ussher_citation"] == "Quam variæ linguis, / habitu tam vestis?"
    assert "libro" in r["p0032_body_l0004.c"]["prefill"]
    assert not any(x.startswith("p0032_body_l0001") for x in r)        # heading
    assert not any("p0032_body_l0005" in x["line_ids"] for x in rows)  # draft line
    assert warnings == ["p0032_body_l0005 is draft: left out (lock it in the annotator)"]


def test_footnote_rows_annotator_kinds(ch1):
    r = _by_id(_rows(ch1)[0])
    assert "p0032_fn_005" not in r                                 # empty
    assert r["p0032_fn_001"]["type"] == "back_ref"
    assert r["p0032_fn_001"]["context"] == "Sic [^]enim ille: “Neque enim Britan-"
    assert r["p0032_fn_001"]["segment_id"] == "seg_p0032_fn_001"
    assert r["p0032_fn_002"]["type"] == "variant"
    assert r["p0032_fn_003"]["ussher_edition"] == "edit. Londini ann. 1607."
    assert "check 1639" in r["p0032_fn_003"]["evidence"]
    assert r["p0032_fn_004"]["work_class"] == "scripture"
    assert r["p0032_fn_006"]["type"] == ""                         # annotator kind 'other'
    assert r["p0032_fn_006"]["work_class"] == "manuscript"
    assert r["p0032_fn_007"]["type"] == "citation"
    assert all(x["status"] == "todo" for x in r.values())


def test_footnote_types_by_pattern_when_kinds_unsorted(tmp_path, monkeypatch):
    ann = tmp_path / "ann"
    ann.mkdir()
    texts = ["al. impetrat.", "i. e. accusatoribus.", "Vid. supr. pag. 31.", "cap. 72.",
             "Baron. annal. tom. 1."]
    _write(ann, _page("p0046", [_line("p0046", 1, "Textus.")],
                      [_fn("p0046", i + 1, t) for i, t in enumerate(texts)]))
    monkeypatch.setitem(ai.CHAPTERS, 2, (46, 46))
    rows, _ = ai.chapter_rows(2, ann_dir=ann, seg_path=tmp_path / "none.jsonl")
    assert [x["type"] for x in rows if x["location"] == "footnote"] == [
        "variant", "gloss", "cross_ref", "back_ref", "citation"]


INVENTORY = """# inventory
### A. Quoted by Ussher in his own voice — testable (n = 2)

| # | Verse | Page / body lines | Source | Verdict |
|---|-------|-------------------|--------|---------|
| 1 | Rom 16:25–26 | p0033 L30–32 (→p0034 L01) | **Beza** (from the Greek/TR) | adapted |
| 2 | Isa 49:6 | p0034 L02–04 | **Tremellius–Junius** (OT) | adapted |

### B. Something else
| 9 | Ps 19:6 | p0040 L08–09 | Jerome | x |
"""


def test_scripture_inventory_goes_to_the_best_covering_quotation(tmp_path):
    md = tmp_path / "inv.md"
    md.write_text(INVENTORY, encoding="utf-8")
    inv = ai.read_scripture_inventory(md)
    assert [e["verse"] for e in inv] == ["Rom 16:25–26", "Isa 49:6"]

    def q(rid, lids):
        return ai._empty_row(ref_id=rid, location="body", type="quotation",
                             line_ids=" ".join(lids), prefill="x", status="todo")
    long_q = q("p0033_body_l0021.q1", [f"p0033_body_l{n:04d}" for n in range(21, 31)])
    rom = q("p0033_body_l0031.q1", ["p0033_body_l0031", "p0033_body_l0032",
                                    "p0034_body_l0001", "p0034_body_l0002"])
    isa = q("p0034_body_l0004.q1", ["p0034_body_l0004", "p0034_body_l0005"])
    assert ai.apply_scripture_inventory([long_q, rom, isa], inv) == []
    assert long_q["status"] == "todo"
    assert rom["author_work"] == "Bible, Rom 16:25–26"
    assert rom["ussher_edition"] == "Beza (from the Greek/TR)"
    assert isa["author_work"] == "Bible, Isa 49:6" and isa["status"] == "verified"


# ---------------------------------------------------------------------------
# Merging with the log
# ---------------------------------------------------------------------------

def test_rerun_keeps_hand_work_and_is_byte_identical(ch1, tmp_path):
    log = tmp_path / "apparatus" / "reference_log.csv"
    fresh, _ = _rows(ch1)
    merged, stats = ai.merge([], fresh, [1])
    assert stats == {"added": len(fresh)}
    ai.write_log(log, merged)

    rows, extra = ai.read_log(log)
    r = _by_id(rows)
    r["p0032_fn_004"].update(status="verified", author_work="Bible, Acts 17:30",
                             notes="checked", type="citation")
    r["p0032_fn_002"]["status"] = "dropped"
    base = r.pop("p0032_fn_003")
    split = [dict(base, ref_id="p0032_fn_003.1", ussher_citation="Camden. Britann. pag. 47."),
             dict(base, ref_id="p0032_fn_003.2", ussher_citation="Fr. Godwin. cap. 3.")]
    edited = [x for x in rows if x["ref_id"] != "p0032_fn_003"] + split
    ai.write_log(log, edited)

    for _ in range(2):
        existing, extra = ai.read_log(log)
        merged, stats = ai.merge(existing, _rows(ch1)[0], [1])
        before = log.read_bytes()
        ai.write_log(log, merged, extra)
    assert log.read_bytes() == before                     # second run changes nothing
    assert "added" not in stats
    r = _by_id(ai.read_log(log)[0])
    assert "p0032_fn_003" not in r                        # split rows count as present
    assert r["p0032_fn_003.2"]["ussher_citation"] == "Fr. Godwin. cap. 3."
    assert r["p0032_fn_003.2"]["source_check"] == "ok"
    assert r["p0032_fn_004"]["notes"] == "checked"
    assert r["p0032_fn_004"]["author_work"] == "Bible, Acts 17:30"
    assert r["p0032_fn_002"]["status"] == "dropped"
    assert log.read_bytes()[:3] == b"\xef\xbb\xbf"          # BOM for Excel


def test_changed_and_missing_sources_are_flagged_not_deleted(ch1):
    ann, _seg = ch1
    fresh, _ = _rows(ch1)
    other = ai._empty_row(ref_id="p0090_fn_001", chapter=4, status="verified",
                          source_check="ok")
    log_rows, _ = ai.merge([other], fresh, [1])

    page = json.loads((ann / "page_p0032.json").read_text(encoding="utf-8"))
    page["footnotes"][3]["text_gold"] = "Act. cap. 17. ver. 31."
    page["footnotes"] = [f for f in page["footnotes"] if f["footnote_id"] != "p0032_fn_006"]
    _write(ann, page)

    merged, stats = ai.merge(log_rows, _rows(ch1)[0], [1])
    r = _by_id(merged)
    assert r["p0032_fn_004"]["source_check"] == "latin_changed"
    assert r["p0032_fn_004"]["ussher_citation"] == "Act. cap. 17. ver. 30."   # hand column kept
    assert r["p0032_fn_006"]["source_check"] == "source_missing"
    assert r["p0090_fn_001"]["source_check"] == "ok"                          # other chapter
    assert stats["other_chapter_kept"] == 1

    r["p0032_fn_004"]["source_sha"] = ""                  # accept the change
    merged, _ = ai.merge(merged, _rows(ch1)[0], [1])
    assert _by_id(merged)["p0032_fn_004"]["source_check"] == "ok"


def test_main_dry_run_writes_nothing(ch1, tmp_path, monkeypatch, capsys):
    ann, seg = ch1
    monkeypatch.setattr(ai, "ANNOTATIONS_DIR", ann)
    monkeypatch.setattr(ai, "SEGMENTS_DIR", seg)
    monkeypatch.setattr(ai, "SCRIPTURE_INVENTORY", tmp_path / "missing.md")
    monkeypatch.setattr(ai, "_diagram_line_ids", lambda: set())
    log = tmp_path / "log.csv"
    assert ai.main(["--chapters", "1", "--log", str(log), "--dry-run"]) == 0
    assert not log.exists()
    assert "ch1:" in capsys.readouterr().out
    assert ai.main(["--chapters", "1", "--log", str(log)]) == 0
    assert log.exists()
