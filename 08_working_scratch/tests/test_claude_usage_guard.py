"""complete_with_usage / model guard (no model calls)."""
import sys
from pathlib import Path

import pytest

_PIPE = Path(__file__).resolve().parent.parent / "pipeline_scripts"
if str(_PIPE) not in sys.path:
    sys.path.insert(0, str(_PIPE))

import translation_adapters as ta  # noqa: E402


class ClaudeLike:
    def __init__(self, models):
        self.models = models

    def complete_text_with_usage(self, prompt):
        return "reply", {"input_tokens": 3, "model_usage": {m: {} for m in self.models}}


class Plain:
    last_usage = {"promptTokenCount": 5}

    def complete_text(self, prompt):
        return "plain"


def test_usage_records_models_seen_and_accepts_expected():
    text, usage = ta.complete_with_usage(ClaudeLike(["claude-opus-4-8"]), "p", expected_model="claude-opus-4-8")
    assert text == "reply" and usage["models_seen"] == ["claude-opus-4-8"] and usage["input_tokens"] == 3


def test_wrong_model_raises():
    with pytest.raises(ta.ModelMismatchError, match="claude-fable-5"):
        ta.complete_with_usage(ClaudeLike(["claude-fable-5"]), "p", expected_model="claude-opus-4-8")


def test_no_reported_model_skips_the_check():
    text, usage = ta.complete_with_usage(ClaudeLike([]), "p", expected_model="claude-opus-4-8")
    assert usage["models_seen"] == []


def test_non_claude_adapter_falls_back_to_last_usage():
    assert ta.complete_with_usage(Plain(), "p") == ("plain", {"promptTokenCount": 5})


def test_slim_args_single_definition():
    import place_markers
    assert place_markers.SLIM_CLI_ARGS is ta.SLIM_CLI_ARGS


def test_claude_judge_and_reconciler_refuse_to_run_without_explicit_model(tmp_path):
    import mqm_judge
    import reconcile_ch2
    with pytest.raises(SystemExit) as e1:
        mqm_judge.main(["--segments", str(tmp_path / "x.jsonl"), "--judge-provider", "anthropic",
                        "--label", "l", "--output", str(tmp_path / "o.jsonl")])
    assert e1.value.code == 2
    with pytest.raises(SystemExit) as e2:
        reconcile_ch2.main(["--provider", "anthropic", "--output", str(tmp_path / "o.jsonl")])
    assert e2.value.code == 2
