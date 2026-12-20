"""Tests for the quote / bracket checks in structural_validate.py."""
import json
import sys
from pathlib import Path

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import structural_validate as sv  # noqa: E402


def run(tmp_path, pairs):
    f = tmp_path / "s.jsonl"
    f.write_text("".join(json.dumps({
        "segment_id": f"seg_p0046_s{i:04d}", "page_id": "p0046", "latin_text": la,
        "translation_history": [{"english": en}]}) + "\n" for i, (la, en) in enumerate(pairs, 1)),
        encoding="utf-8")
    return sv.validate_quotes(f, start_page=None, end_page=None)


def names(flags):
    return [f["flag"] for f in flags]


def test_quote_classification_straight_and_curly():
    assert sv.quote_marks('" Post ... “x” end."') == (2, 2)
    assert sv.quote_marks("it's 'nested'") == (0, 0)
    assert sv.quote_marks('said "yes" now') == (1, 1)


def test_dropped_open_and_close_flagged(tmp_path):
    f = run(tmp_path, [('" Post Dominicae gloriam', "After the glory"),
                       ('nomen sortiuntur."', "take their name.")])
    assert names(f) == ["QUOTE_OPEN_DROPPED", "QUOTE_CLOSE_DROPPED"]


def test_balanced_and_english_only_quotes_not_flagged(tmp_path):
    assert run(tmp_path, [('"a" b', '"a" b'), ("Liber de re", 'the book "On the Matter"')]) == []


def test_quotation_across_sentences_kept_is_clean(tmp_path):
    assert run(tmp_path, [('" Post gloriam.', '"After the glory.'), ('Et ille.', 'And he.'),
                          ('Finis."', 'The end."')]) == []


def test_span_divergence_when_english_never_closes(tmp_path):
    f = run(tmp_path, [('" Post gloriam.', '"After the glory.'), ('Et ille."', 'And he.')])
    assert "QUOTE_CLOSE_DROPPED" in names(f)


def test_brackets_and_parens(tmp_path):
    f = run(tmp_path, [("Ecclesia [Anglicana] (vide)", "the English church, see")])
    assert set(names(f)) == {"BRACKET_DROPPED", "PAREN_CHANGED"}
