"""Tests for reconcile_ch2 (no model calls: a fake adapter stands in)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import reconcile_ch2 as rc  # noqa: E402


class FakeAdapter:
    last_usage = None

    def __init__(self, payload):
        self.payload = payload
        self.prompts = []

    def complete_text(self, prompt):
        self.prompts.append(prompt)
        return json.dumps(self.payload)


ENGLISH = {"opus48": "Two kings granted land.", "gemini31": "Each of the kings granted land.",
           "gpt61sol": "Two kings granted land.", "fable5": "To each of them land was granted."}
ISSUES = {"gemini31": {"opus": [{"severity": "major", "dimension": "Accuracy", "error_type": "Mistranslation",
                                 "span": "Each of the kings", "description": "unicuique eorum is dative"}]}}


def test_blind_order_is_deterministic_and_complete():
    a = rc.blind_order("seg_p0047_s0001", list(ENGLISH))
    assert a == rc.blind_order("seg_p0047_s0001", list(ENGLISH))
    assert sorted(a) == sorted(ENGLISH)


def test_prompt_hides_model_names_and_attaches_issue_to_right_candidate():
    prompt, labels = rc.build_prompt("seg_p0047_s0001", "Latin text", ENGLISH, ISSUES, "Baker text")
    for name in ENGLISH:
        assert name not in prompt
    gem_label = next(k for k, v in labels.items() if v == "gemini31")
    block = prompt.split(f"[{gem_label}]")[1].split("\n\n")[0]
    assert "Judge claims against this candidate" in block and "unicuique eorum" in block
    assert "BAKER (1930) REFERENCE" in prompt
    assert "BAKER (1930) REFERENCE" not in rc.build_prompt("x", "L", ENGLISH, ISSUES, None)[0]


def test_trivial_unit_skips_model_call():
    ad = FakeAdapter({})
    rec = rc.reconcile_unit(ad, "seg_p0046_s0001", "L", {"a": "Same.", "b": "same."}, {}, None)
    assert rec["model_called"] is False and rec["final_english"] == "Same." and not ad.prompts


def test_identical_text_with_issue_still_calls_model():
    ad = FakeAdapter({"final_english": "X", "base": "A", "decision": "d", "issue_rulings": [],
                      "needs_human": False, "confidence": "high"})
    rc.reconcile_unit(ad, "s", "L", {"a": "Same.", "b": "Same."},
                      {"a": {"opus": [{"severity": "minor", "span": "Same"}]}}, None)
    assert ad.prompts


def test_reconcile_maps_labels_back_to_models():
    ad = FakeAdapter({"final_english": "To each of them, one portion of land.", "base": "composite",
                      "decision": "dative", "issue_rulings": [{"candidate": "A", "span": "s", "verdict": "accept",
                                                                "reason": "r"}],
                      "baker_note": "", "needs_human": False, "confidence": "high"})
    rec = rc.reconcile_unit(ad, "seg_p0047_s0001", "L", ENGLISH, ISSUES, None)
    assert rec["issue_rulings"][0]["candidate"] == rec["candidate_order"]["A"]
    assert rec["base"] == "composite" and rec["model_called"] and not rec["baker_used"]


def test_parse_rejects_missing_final_english():
    try:
        rc.parse_result(json.dumps({"final_english": "", "base": "A"}), {"A": "opus48"})
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_prompt_keeps_quotes_rule_and_chapter_context():
    p, _ = rc.build_prompt("seg_p0032_s0001", "Latin", ENGLISH, ISSUES, None,
                           context="ch. I: the Apostles in Britain")
    assert "never balance, move or drop it" in p            # quote/bracket preservation rule
    assert "ch. I: the Apostles in Britain" in p and "Glastonbury" not in p.split("RULES:")[0]
    assert "__CONTEXT__" not in p
    assert "ch. II: Glastonbury" in rc.build_prompt("seg_p0046_s0001", "Latin", ENGLISH, ISSUES, None)[0]
