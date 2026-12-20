"""Translator's notes in the facing-page exporter: anchors, numbering, end-of-chapter list."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import export_latex_facing as ex  # noqa: E402
import tnotes_export as tne  # noqa: E402

BS = chr(92)   # backslash


def note(anchor, text="A note.", sid="seg_p0050_s0001", **kw):
    return {"segment_id": sid, "anchor": anchor, "note": text, "english_sha256": tne.sha("E"), **kw}


# ---- anchor placement ------------------------------------------------------------------------

def test_anchor_end_plain_and_whitespace():
    raw = "He gave twelve hides to Glastonbury, and left."
    assert tne.anchor_end(raw, "to Glastonbury") == raw.index("to Glastonbury") + len("to Glastonbury")
    assert tne.anchor_end("to  \n Glastonbury", "to Glastonbury") == len("to  \n Glastonbury")


def test_anchor_end_sees_through_carets_and_layout_tokens():
    raw = "gave to Glaston^abury, and ⟦¶⟧ left"
    end = tne.anchor_end(raw, "Glastonbury")
    assert raw[:end].endswith("bury")
    assert tne.anchor_end("a ⟦q⟧ b", "a b") is not None


def test_anchor_end_requires_exactly_one_occurrence():
    assert tne.anchor_end("twelve and twelve", "twelve") is None
    assert tne.anchor_end("nothing here", "elsewhere") is None
    assert tne.anchor_end("anything", "") is None


def test_mark_notes_inserts_after_each_anchor_and_only_once():
    n = tne.Numberer()
    notes = [note("to Glastonbury", "N1"), note("twelve hides", "N2")]
    raw = "He gave twelve hides to Glastonbury."
    out, placed_notes = tne.mark_notes(raw, notes, set(), n)
    assert [x["note"] for x in placed_notes] == ["N2", "N1"]            # text order
    assert out.index(tne.P_TN_O) < out.index("to Glastonbury")           # first mark follows 'twelve hides'
    assert out.count(tne.P_TN_O) == 2 and out.endswith("." )
    placed = {f"{x['segment_id']}|{x['anchor']}" for x in notes}
    again, none_left = tne.mark_notes(raw, notes, placed, tne.Numberer())
    assert again == raw and none_left == []                              # already placed in an earlier piece


def test_mark_notes_ignores_notes_whose_anchor_is_not_in_this_piece():
    out, hit = tne.mark_notes("Another part.", [note("to Glastonbury")], set(), tne.Numberer())
    assert out == "Another part." and hit == []


# ---- currency, loading, text -----------------------------------------------------------------

def test_is_current_compares_hash_of_printed_english():
    assert tne.is_current(note("x"), "E") and tne.is_current(note("x"), "  E \n")
    assert not tne.is_current(note("x"), "E edited")


def test_load_notes_drops_blocking_with_a_warning(tmp_path):
    p = tmp_path / "n.jsonl"
    ok = note("a", sid="u1", blocking=False, flags={"hard": []})
    bad = note("b", sid="u2", blocking=True, flags={"hard": ["anchor_count:0"]})
    p.write_text(json.dumps(ok) + "\n" + json.dumps(bad) + "\n", encoding="utf-8")
    report = {"warnings": []}
    got = tne.load_notes(p, report)
    assert list(got) == ["u1"] and "u2" in report["warnings"][0]


def test_note_tex_turns_asterisk_italics_into_emph():
    out = tne.note_tex("The *dedit* is dative; see *Annales*.", lambda s: s.upper())
    assert out == "THE " + BS + "emph{DEDIT}" + " IS DATIVE; SEE " + BS + "emph{ANNALES}" + "."


# ---- numbering -------------------------------------------------------------------------------

def test_numberer_is_one_continuous_counter():
    n = tne.Numberer()
    i, j = n.add(note("a", "A", sid="u1")), n.add(note("b", "B", sid="u2"))
    assert n.take(j)[0] == 1 and n.take(i)[0] == 2                      # numbered in the order taken
    assert [p["number"] for p in n.printed] == [1, 2] and n.printed[0]["note"] == "B"


def test_to_tex_numbers_notes_continuously_and_leaves_ussher_letters_alone():
    n = tne.Numberer()
    t1 = "Text" + tne.P_TN_O + str(n.add(note("x", "N1"))) + tne.P_TN_C + " and ^a more" + \
         tne.P_TN_O + str(n.add(note("y", "N2"))) + tne.P_TN_C + "."
    out1 = ex.to_tex(t1, lambda letter: "Ussher " + letter, tn=n)
    sup = lambda k: BS + "textsuperscript{" + str(k) + "}"           # noqa: E731
    assert sup(1) in out1 and sup(2) in out1 and out1.index(sup(1)) < out1.index(sup(2))
    assert BS + "fnx{a}{Ussher a}" in out1                                # the print's own letter
    t2 = "Next page" + tne.P_TN_O + str(n.add(note("z", "N3"))) + tne.P_TN_C
    assert sup(3) in ex.to_tex(t2, lambda _l: None, tn=n)                 # not restarted for a new text
    assert [p["number"] for p in n.printed] == [1, 2, 3]


def test_to_tex_without_numberer_drops_note_marks_and_keeps_text():
    n = tne.Numberer()
    t = "Text" + tne.P_TN_O + str(n.add(note("x"))) + tne.P_TN_C + "."
    assert ex.to_tex(t, lambda _l: None) == "Text."


def test_note_inside_an_ussher_footnote_gets_a_numeral_not_a_second_footnote():
    n = tne.Numberer()
    body = ex.to_tex("Fn text" + tne.P_TN_O + str(n.add(note("x", "N"))) + tne.P_TN_C, lambda _l: None,
                     tn=n, in_fn=True)
    assert BS + "textsuperscript{1}" in body and "footnote" not in body and n.pending == []


# ---- end-of-chapter list and document --------------------------------------------------------

PRINTED = [{"number": 1, "segment_id": "u1", "anchor": "to Glastonbury", "note": "*Glastoniae* is dative."},
           {"number": 2, "segment_id": "u2", "anchor": "the Most High", "note": "The reading is uncertain."}]


def test_notes_section_lists_each_note_under_its_number_with_its_referent():
    s = ex.notes_section(PRINTED)
    assert "{1.}" in s and "{2.}" in s and BS + "textbf{" + BS + "hyperlink{tnref-1}{1.}}" in s
    assert BS + "hypertarget{tn-1}{}" in s and BS + "hypertarget{tn-2}{}" in s     # in-text numerals land here
    assert BS + "emph{to Glastonbury}" in s and BS + "emph{Glastoniae}" in s
    assert s.index("to Glastonbury") < s.index("the Most High")
    assert "Translator" in s and "not " in s and "language model" in s     # provisional statement


def _doc(tnotes):
    return ex.render_document([], font="Libertinus Serif", greekfont="Libertinus Serif", title="T", edition="E",
                              tnotes=tnotes)


def test_render_document_puts_the_list_after_the_last_spread_and_only_when_given():
    with_notes, without = _doc(PRINTED), _doc(None)
    assert "Translator" in with_notes and "Translator" not in without
    assert with_notes.index("lastspread") < with_notes.index("Translator's Notes")   # page check unaffected
    assert "manyfoot" not in with_notes and "footnoteT" not in with_notes             # no second footnote series
    assert with_notes.rstrip().endswith(BS + "end{document}")


def test_numerals_link_to_their_note_and_back():
    n = tne.Numberer()
    t = "Text" + tne.P_TN_O + str(n.add(note("x", "N1"))) + tne.P_TN_C + " more" +         tne.P_TN_O + str(n.add(note("y", "N2"))) + tne.P_TN_C
    out = ex.to_tex(t, lambda _l: None, tn=n)
    for k in (1, 2):
        assert BS + "hypertarget{tnref-%d}{}" % k + BS + "hyperlink{tn-%d}{" % k + BS + "textsuperscript{%d}}" % k in out


def test_hyperref_only_with_notes_and_leaves_ussher_footnotes_alone():
    assert "hyperref" in _doc(PRINTED) and "hyperfootnotes=false" in _doc(PRINTED)
    assert "hyperref" not in _doc(None)
