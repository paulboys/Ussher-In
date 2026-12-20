"""Tests for apply_layout.py (no model calls)."""
import sys
from pathlib import Path

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import apply_layout as al  # noqa: E402


def L(lid, block="prose", para=False, il="none", text=""):
    return {"line_id": lid, "text_gold": text, "layout": {
        "block": block, "para_start": para, "centered": False,
        "indent_left": il, "indent_right": "none", "smaller_type": False}}


def test_line_tokens_verse_block_resume_and_further_indent():
    lines = [L("a"), L("b", para=True), L("c", "verse", il="small"), L("d", "verse", il="large"),
             L("e", "verse", il="small"), L("f"), L("g"), L("h", "block_quote"), L("i", "block_quote"),
             L("j", para=True), L("k", "heading"), L("l", "argument"), L("m", "argument")]
    t = al.line_tokens(lines)
    assert t == {"b": "⟦¶⟧", "c": "⟦v⟧", "d": "⟦v+⟧", "e": "⟦v⟧", "f": "⟦p⟧",
                 "h": "⟦q⟧", "j": "⟦¶⟧", "k": "⟦h⟧", "l": "⟦a⟧"}


def test_offsets_through_hyphen_and_carets_exact():
    texts = ["est: a quibus chro-", "nicis citati:", "Intrat Avalloniam"]
    latin = "est: a quibus chronicis citati^g: Intrat Avalloniam"
    offs, exact = al.line_offsets(latin, texts)
    assert exact
    assert latin[offs[1]:].startswith("nicis") and latin[offs[2]:].startswith("Intrat")
    marked = al.mark_latin(latin, offs, ["", "", "⟦v⟧"])
    assert marked == "est: a quibus chronicis citati^g: ⟦v⟧Intrat Avalloniam"


def test_offsets_survive_a_later_emendation():
    texts = ["poemate scripsit", "Intrat Avalloniam"]
    latin = "poemate^q scripsit, Intrat Avalloniam"           # comma added after OCR
    offs, exact = al.line_offsets(latin, texts)
    assert not exact and latin[offs[1]:].startswith("Intrat")


def test_leading_only():
    assert al.leading_only("⟦¶⟧⟦v⟧Josephes")
    assert not al.leading_only("isti: ⟦v⟧Joseph")


def test_quote_moves_inside_token_and_flags():
    assert al.tokens_outside_quotes('of course, "⟦v⟧Who drew') == 'of course, ⟦v⟧"Who drew'
    assert al.review_flags("⟦v⟧After he ⟦v⟧had governed the year") == ["short verse line: 'After he'"]
    assert al.review_flags("⟦v⟧What grace is hers? ⟦v+⟧Attic mothers") == []


def test_validate_english():
    la = "Atque isti: ⟦v⟧Joseph cum sociis ⟦v⟧Ad terram"
    src = "And these: Philip bade Joseph cross with his companions to the land"
    good = "And these: ⟦v⟧Philip bade Joseph cross with his companions ⟦v⟧to the land"
    assert al.validate_english(good, src, la) is None
    assert "changed" in al.validate_english(good.replace("bade", "told"), src, la)
    assert "sequence" in al.validate_english("⟦v⟧" + src, src, la)
