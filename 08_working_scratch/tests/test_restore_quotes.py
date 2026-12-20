"""Tests for restore_quotes.py validation (no model calls)."""
import sys
from pathlib import Path

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import restore_quotes as rq  # noqa: E402

LA = '" Post gloriam, dispersi.'
OLD = "After the glory, they were scattered."


def test_missing_marks_reports_what_is_absent():
    assert rq.missing_marks(LA, OLD) == ["1 opening quotation mark(s)"]
    assert rq.missing_marks('end."', "the end.") == ["1 closing quotation mark(s)"]
    assert rq.missing_marks("plain", "plain") == []


def test_valid_insertion_accepted():
    assert rq.validate_reply('"After the glory, they were scattered.', OLD, LA) is None


def test_reworded_or_incomplete_replies_rejected():
    assert "changed" in rq.validate_reply('"After the glory, they dispersed.', OLD, LA)
    assert "still missing" in rq.validate_reply(OLD, OLD, LA)


def test_existing_quote_must_not_be_removed():
    la, old = '" a" b "c', '"a" b c'
    assert rq.validate_reply('a b "c', old, la) is not None     # dropped an existing pair
