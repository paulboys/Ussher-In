"""Tests for export_latex_facing.py (no TeX needed)."""
import re
import sys
from pathlib import Path

import pytest

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import export_latex_facing as ex  # noqa: E402
import render_interlinear as ri  # noqa: E402


def tex(text, fns=None, **kw):
    fns = fns or {}
    return ex.to_tex(text, lambda l: fns.get(l), **kw)


# --- character handling ------------------------------------------------------

def test_long_s_and_ligatures_normalised_and_logged():
    log = []
    out = tex("hi\u017ftoriam e\ufb00usi A\ufb04uenter \ufb01nes", log=log)
    assert out == "historiam effusi Affluenter fines"
    assert "hi\u017ftoriam -> historiam" in log and len(log) == 4


def test_small_caps_become_textsc_runs():
    assert tex("I\u0274\u1d05\u1d0fs") == r"I\textsc{ndo}s"


def test_greek_wrapped_and_middle_dot_becomes_ano_teleia():
    out = tex("\u03bd\u03cc\u03bc\u03bf\u03c5\u03c2\u00b7 quod")
    assert out.startswith(r"\gr{\u03bd".replace(r"\u03bd", "\u03bd"))
    assert "\u0387" in out and "\u00b7" not in out


def test_insular_r_goes_to_fallback_font():
    assert tex("Hẏdelandeꞃ") == "Hẏdelande\\insular{ꞃ}"


def test_tironian_et_wynn_and_insular_g_go_to_fallback_font():
    assert tex("cinᵹ ⁊ ƿ") == "cin\\insular{ᵹ} \\insular{⁊} \\insular{ƿ}"


def test_tex_specials_escaped():
    assert tex("a & b 50% $x_1 #2 {y} ~") == r"a \& b 50\% \$x\_1 \#2 \{y\} \textasciitilde{}"


def test_smart_quotes():
    assert tex('He said "yes" and \'real blood\'') == "He said \u201cyes\u201d and \u2018real blood\u2019"


# --- footnotes ----------------------------------------------------------------

def test_caret_becomes_fnx_with_print_letter_and_text():
    out = tex("partem^l enim", {"l": "Hist. Anglic."})
    assert out == r"partem\fnx{l}{Hist. Anglic.} enim"


def test_missing_footnote_is_reported_not_silent():
    miss = []
    out = tex("a^z b", {}, missing=miss)
    assert miss == ["z"] and "footnote missing" in out


# --- split rule ---------------------------------------------------------------

def S(i, la, en):
    return ex.Sentence(f"s{i}", "", "", la, en)


def test_split_only_at_sentence_boundaries_and_keeps_order():
    groups, warns = ex.split_sentences([S(1, 10, 10), S(2, 10, 20), S(3, 10, 5), S(4, 5, 5)], 30)
    assert [[s.seg_id for s in g] for g in groups] == [["s1", "s2"], ["s3", "s4"]]
    assert warns == []


def test_either_side_overflow_triggers_split():
    groups, _ = ex.split_sentences([S(1, 25, 5), S(2, 10, 5)], 30)  # Latin side overflows
    assert len(groups) == 2


def test_oversize_single_sentence_stays_whole_and_is_flagged():
    groups, warns = ex.split_sentences([S(1, 50, 5), S(2, 5, 5)], 30)
    assert [len(g) for g in groups] == [1, 1] and "exceeds" in warns[0]


def test_no_split_when_it_fits():
    groups, _ = ex.split_sentences([S(1, 5, 5), S(2, 5, 5)], 30)
    assert len(groups) == 1


# --- real ch1 data (integration; no model, no TeX) ------------------------------

@pytest.fixture(scope="module")
def ch1_export():
    saved = ri._SEGMENTS_NAME
    ri._SEGMENTS_NAME = "segments_sentences_xpage.jsonl"
    try:
        segs = ri.load_segments("part1")
    finally:
        ri._SEGMENTS_NAME = saved   # module global: restore so later test files see the default
    bundles = [b for b in ri.group_by_page(segs, part=None) if ri._page_in_range(b.page_id, 32, 45)]
    report = {"warnings": [], "split_spreads": [], "normalisations": []}
    spreads = ex.build_spreads(bundles, cpl=54, capacity=36.0, report=report)
    doc = ex.render_document(spreads, font="Libertinus Serif", greekfont="Libertinus Serif",
                             title="Chapter I", edition="test")
    return spreads, report, doc


def test_ch1_every_caret_resolved_and_no_stray_markers(ch1_export):
    spreads, report, doc = ch1_export
    assert not [w for w in report["warnings"] if "no footnote record" in w or "never referenced" in w
                or "carets" in w or "duplicate" in w], report["warnings"]
    assert "footnote missing" not in doc
    assert not re.search(r"\^[A-Za-z]", doc)          # no raw carets left
    assert "\ufffd" not in doc


def test_ch1_letters_come_from_print_and_each_page_pairs_la_en(ch1_export):
    spreads, _, doc = ch1_export
    # count invocations only (own line), not the \newcommand definitions in the preamble
    inv = lambda m: len(re.findall(r"^\\" + m + r"$", doc, flags=re.M))
    assert inv("startverso") == inv("startrecto") == len(spreads)
    assert len(re.findall(r"\\fnx\{[a-z]\}", doc)) % 2 == 0   # Latin + English each carry every note


def test_ch1_no_long_s_or_ligatures_or_unicode_small_caps_survive(ch1_export):
    _, _, doc = ch1_export
    assert not any(c in doc for c in ex.LIGATURES)
    assert not any(c in doc for c in ex.SMALL_CAPS)


def test_printed_label_derives_from_offset_and_records_it(monkeypatch, tmp_path):
    # p0038's annotation now carries printed_page_num, so derive against an empty
    # annotation dir to exercise the offset path.
    real_dir = ex.ANNOT_DIR
    monkeypatch.setattr(ex, "ANNOT_DIR", tmp_path)
    derived = []
    assert ex.printed_label("p0038", 21, derived) == "p. 17"          # no annotation value
    assert derived == ["p0038 -> p. 17"]
    assert ex.printed_label("p0038", None) == "scan p. 38"            # offset disabled
    monkeypatch.setattr(ex, "ANNOT_DIR", real_dir)
    assert ex.printed_label("p0054", 21, derived) == "p. 33"          # annotation value wins
    assert len(derived) == 1


def test_page_check_flags_overflowed_spread():
    assert ex.page_check(1, 36, 18)["page_check"] == "ok"
    assert ex.page_check(1, 38, 18)["page_check"].startswith("MISMATCH")
    assert ex.page_check(None, 36, 18)["page_check"] == "unknown"


def test_spread_labels_emitted_once(ch1_export):
    _, _, doc = ch1_export
    assert doc.count(r"\label{firstspread}") == 1 and doc.count(r"\label{lastspread}") == 1


def test_carried_lines_counts_this_pages_lines_only():
    seg = {"source_line_ids": ["p0046_body_l0015", "p0046_body_l0016",
                               "p0047_body_l0001", "p0047_body_l0016"]}
    assert ex.carried_lines(seg, "p0047") == 16
    assert ex.carried_lines(seg, "p0048") is None
    assert ex.carried_lines(None, "p0047") is None


def test_cue_text_variants():
    b = ri.PageBundle.__new__(ri.PageBundle)
    b.continued_from, b.body = {"from_page": "p0046"}, [{}]
    assert ex.reader_cue(b, "p. 26", "p. 25", 16, True) == (
        "The first 16 lines of p. 26 in the 1847 edition complete a sentence that begins "
        "on p. 25. The whole sentence is printed with p. 25, on the preceding spread.")
    assert ex.reader_cue(b, "p. 26", "p. 25", 1, False).startswith("The first line of p. 26")
    assert "on an earlier spread" in ex.reader_cue(b, "p. 26", "p. 25", 1, False)
    b.body = []
    assert ex.reader_cue(b, "p. 26", "p. 25", 40, True).startswith("All of p. 26")
    b.continued_from = None
    assert ex.reader_cue(b, "p. 26", "p. 25", 16, True) == ""


def test_cue_sits_on_latin_page_before_latin_text(ch1_export):
    _, _, doc = ch1_export
    for m in re.finditer(r"\\cue\{", doc):
        before = doc[:m.start()]
        assert before.rfind(r"\startverso") > before.rfind(r"\startrecto")   # verso side
        assert doc.find(r"\begin{otherlanguage}{latin}", m.start()) < doc.find(r"\startrecto", m.start())


def test_keep_whole_suppresses_anchor_split():
    saved = ri._SEGMENTS_NAME
    ri._SEGMENTS_NAME = "segments_sentences_xpage.jsonl"
    try:
        segs = ri.load_segments("part1")
    finally:
        ri._SEGMENTS_NAME = saved
    bundles = [b for b in ri.group_by_page(segs, part=None) if ri._page_in_range(b.page_id, 32, 32)]
    base = {"warnings": [], "split_spreads": [], "normalisations": []}
    ex.build_spreads(bundles, cpl=66, capacity=40.0, report=base)
    assert base.get("anchor_split_sentences")                       # ch1 p0032 s0003 splits by default
    rep = {"warnings": [], "split_spreads": [], "normalisations": []}
    spreads = ex.build_spreads(bundles, cpl=66, capacity=40.0, report=rep,
                               keep_whole={"seg_p0032_s0003": "test"})
    assert not rep.get("anchor_split_sentences") and rep["kept_whole"] == ["seg_p0032_s0003: test"]
    assert not [w for w in rep["warnings"] if "seg_p0032_s0003" in w and "exceed" in w or "no usable" in w]
    assert sum("seg_p0032_s0003" in s.seg_id for sp in spreads for s in sp.sentences) == 1


# --- print layout tokens (apply_layout.py sidecar) -------------------------------

def test_render_layout_verse_block_and_resume():
    out = ex.render_layout("citati: ⟦v⟧Intrat ⟦v⟧Flos eorum. ⟦v+⟧Josephes ⟦p⟧Atque isti: ⟦¶⟧Habetur")
    assert out.startswith("\\noindent citati:")
    assert "\\begin{usverse}\nIntrat\\\\\nFlos eorum.\\\\\n\\hspace*{1.5em}Josephes\n\\end{usverse}" in out
    assert "\n\n\\noindent Atque isti:" in out and out.endswith("\n\nHabetur")
    assert "⟦" not in out


def test_render_layout_heading_argument_quote():
    out = ex.render_layout("⟦h⟧CAP. II. ⟦a⟧De duodecim discipulis ⟦¶⟧Ad Glastoniensium ⟦q⟧Post Dominicae ⟦p⟧Sic")
    assert "{\\centering\\large CAP. II.\\par}\\medskip" in out
    assert "\\hangafter=1 De duodecim discipulis\\par}\\medskip" in out
    assert "\\begin{quote}\\small\nPost Dominicae\n\\end{quote}" in out
    assert not out.startswith("\\noindent")              # opens with a token, not a carried-over line


def test_render_layout_drops_translation_slashes_in_verse_only():
    out = ex.render_layout("a / b ⟦v⟧the Parrhasian / oxen ⟦v+⟧well enough / ⟦p⟧c / d")
    assert "the Parrhasian oxen\\\\" in out and "well enough\n\\end{usverse}" in out
    assert out.startswith("\\noindent a / b") and out.endswith("c / d")


def test_render_layout_plain_text_is_one_continuing_paragraph():
    assert ex.render_layout("unus. duo.") == "\\noindent unus. duo."


def test_est_cost_layout_mode_counts_verse_lines():
    verse = "isti: " + " ".join(f"⟦v⟧line {i}" for i in range(10)) + " ⟦p⟧" + "x" * 66
    c = ex.est_cost(verse, [], 66, joined=True)
    assert 12 <= c <= 13.5                                 # 10 verse lines + skips + 1 prose line
    assert ex.est_cost("x" * 33, [], 66, joined=True) == 0.5   # run-on text is fractional
    assert ex.est_cost("x" * 33, [], 66) == 1.6                 # old mode: whole line + skip


def test_stale_markup_is_reported_and_not_used():
    saved = ri._SEGMENTS_NAME
    ri._SEGMENTS_NAME = "segments_sentences_xpage.jsonl"
    try:
        segs = ri.load_segments("part1")
    finally:
        ri._SEGMENTS_NAME = saved
    bundles = [b for b in ri.group_by_page(segs, part=None) if ri._page_in_range(b.page_id, 32, 32)]
    sid = bundles[0].body[0]["segment_id"]
    rep = {"warnings": [], "split_spreads": [], "normalisations": []}
    stale = {sid: [{"segment_id": sid, "latin_source": "old", "english_source": "old",
                    "latin_marked": "⟦¶⟧old", "english_marked": "⟦¶⟧old"}]}
    spreads = ex.build_spreads(bundles, cpl=66, capacity=40.0, report=rep, markup=stale)
    assert any("stale" in w and sid in w for w in rep["warnings"])
    assert not any("⟦" in s.la_tex for sp in spreads for s in sp.sentences)


def test_reader_cue_has_no_internal_ids(ch1_export):
    _, report, doc = ch1_export
    assert "seg_p" not in doc and not re.search(r"\bl00\d\d\b", doc)   # no segment/line ids in the book
    assert "a sentence that begins on p. " in doc and "on the preceding spread" in doc   # no-break space
    assert "scan p." not in doc                                          # ch1 labels derived, not scan idx
    assert report["derived_page_labels"]                                 # and recorded as derived


def test_quote_gate_warns_and_quote_ok_waives():
    saved = ri._SEGMENTS_NAME
    ri._SEGMENTS_NAME = "segments_sentences_xpage.jsonl"
    try:
        segs = ri.load_segments("part1")
    finally:
        ri._SEGMENTS_NAME = saved
    bundles = [b for b in ri.group_by_page(segs, part=None) if ri._page_in_range(b.page_id, 32, 32)]
    first = bundles[0].body[0]
    sid = first["segment_id"]
    bundles[0].body[0] = dict(first, latin_text='" ' + (first["latin_text"] or ""))

    def warnings(**kw):
        rep = {"warnings": [], "split_spreads": [], "normalisations": []}
        ex.build_spreads(bundles, cpl=66, capacity=40.0, report=rep, **kw)
        return [w for w in rep["warnings"] if sid in w and "double quotation" in w]

    assert warnings()
    assert not warnings(quote_ok={sid: "test"})


def test_abbreviations_page_lists_every_row_and_is_optional(tmp_path):
    csv_path = tmp_path / "abbr.csv"
    csv_path.write_text("abbreviation,full_title,what_it_is\n"
                        "PL,\"Patrologia Latina, ed. J.-P. Migne\",Volume and column.\n"
                        "SC,Sources Chrétiennes,The number is the volume.\n", encoding="utf-8")
    rows = ex.load_abbreviations(csv_path)
    assert [r["abbreviation"] for r in rows] == ["PL", "SC"]
    sec = ex.abbreviations_section(rows)
    assert "Abbreviations and conventions" in sec
    assert r"\item[\textbf{PL}]" in sec and "Sources Chrétiennes" in sec
    assert ex.abbreviations_section([]) == ""
    assert ex.load_abbreviations(tmp_path / "missing.csv") == []


def test_shared_abbreviations_file_covers_series_cited_in_ch1():
    import json, re
    rows = ex.load_abbreviations(ex.ABBREVIATIONS_FILE)
    listed = {r["abbreviation"] for r in rows}
    seg = ex.WORKSPACE_ROOT / "03_segmented_text" / "part1" / "segments_sentences_xpage_reconciled_ch1.jsonl"
    used = set()
    for line in seg.read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        eng = d["translation_history"][-1]["english"]
        for br in re.findall(r"\[[^\]]*\]", eng):
            used |= set(re.findall(r"\b(PL|PG|CSEL|CCSL|CCCM|SC|GCS|MGH|Loeb)\b", br))
    assert used <= listed, used - listed
