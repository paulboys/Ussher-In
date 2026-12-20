"""draft_translator_notes: no model calls (fake adapter)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline_scripts"))

import draft_translator_notes as dn  # noqa: E402


class FakeAdapter:
    last_usage = None

    def __init__(self, payload):
        self.payload, self.prompts = payload, []

    def complete_text(self, prompt):
        self.prompts.append(prompt)
        return json.dumps(self.payload)


def unit(**kw):
    rec = {"decision": "Took A; dative of recipient.", "needs_human": False, "confidence": "high",
           "model_called": True,
           "issue_rulings": [{"candidate": "opus48", "span": "of Glastonbury", "verdict": "accept",
                              "reason": "dedit governs the dative"}],
           "baker_note": "Baker has twelve hides", **kw}
    return {"segment_id": "seg_p0050_s0006", "latin": "Arviragus dedit Glastoniæ duodena.",
            "english": "Arviragus gave twelve hides to Glastonbury.", "record": rec}


def test_prompt_excludes_baker_and_candidate_labels():
    p = dn.build_prompt(unit())
    assert "Baker" not in p.split("EDITOR'S RECORD")[1] and "twelve hides to Glastonbury" in p
    assert "opus48" not in p and "dedit governs the dative" in p


def test_prompt_carries_flags_and_manual_correction():
    p = dn.build_prompt(unit(needs_human=True, confidence="medium", manual_correction="restored Arviragus"))
    assert "needs a human decision" in p and "confidence in the English was medium" in p
    assert "restored Arviragus" in p


def test_parse_null_ok_and_anchor_failures():
    en = "Arviragus gave twelve hides to Glastonbury, and twelve more."
    assert dn.parse_result('{"note": null}', en)["status"] == "null"
    ok = dn.parse_result('{"anchor": "to Glastonbury", "note": "*Glastoniæ*  is dative."}', en)
    assert ok["status"] == "ok" and ok["note"] == "*Glastoniæ* is dative."
    assert dn.parse_result('{"anchor": "twelve", "note": "x"}', en)["status"] == "anchor_ambiguous"
    assert dn.parse_result('{"anchor": "nowhere", "note": "x"}', en)["status"] == "anchor_not_found"
    assert dn.parse_result("not json", en)["status"] == "bad_output"


def test_draft_unit_records_hash_and_usage():
    a = FakeAdapter({"latin_anchor": "Glastoniæ", "anchor": "to Glastonbury", "note": "Dative."})
    r = dn.draft_unit(a, unit())
    assert r["status"] == "ok" and r["english_sha256"] == dn.sha(unit()["english"])
    assert "usage" in r


def test_load_units_only_model_called_and_uses_printed_english(tmp_path):
    seg = tmp_path / "s.jsonl"
    seg.write_text("".join(json.dumps(x) + "\n" for x in [
        {"segment_id": "seg_p0050_s0001", "latin_text": "Latin.^a",
         "translation_history": [{"english": "First^a text."}, {"english": "Final^a text."}]},
        {"segment_id": "seg_p0050_s0002", "latin_text": "Idem.", "translation_history": [{"english": "Same."}]},
        {"segment_id": "seg_p0040_s0001", "latin_text": "Early.", "translation_history": [{"english": "E."}]},
    ]), encoding="utf-8")
    rec = tmp_path / "r.jsonl"
    rec.write_text("".join(json.dumps(x) + "\n" for x in [
        {"segment_id": "seg_p0050_s0001", "model_called": True, "decision": "d"},
        {"segment_id": "seg_p0050_s0002", "model_called": False, "decision": "identical, no issues"},
        {"segment_id": "seg_p0040_s0001", "model_called": True, "decision": "d"},
    ]), encoding="utf-8")
    us = dn.load_units(seg, rec)
    assert [u["segment_id"] for u in us] == ["seg_p0050_s0001"]
    assert us[0]["english"] == "Final text." and us[0]["latin"] == "Latin."


def test_resume_skips_finished_and_retries_anchor_failures(tmp_path, monkeypatch):
    seg, rec, out = tmp_path / "s.jsonl", tmp_path / "r.jsonl", tmp_path / "o.jsonl"
    seg.write_text("".join(json.dumps({"segment_id": f"seg_p0050_s000{i}", "latin_text": "L.",
                                       "translation_history": [{"english": "E text."}]}) + "\n"
                           for i in (1, 2)), encoding="utf-8")
    rec.write_text("".join(json.dumps({"segment_id": f"seg_p0050_s000{i}", "model_called": True,
                                       "decision": "d"}) + "\n" for i in (1, 2)), encoding="utf-8")
    out.write_text(json.dumps({"segment_id": "seg_p0050_s0001", "status": "null"}) + "\n" +
                   json.dumps({"segment_id": "seg_p0050_s0002", "status": "anchor_not_found"}) + "\n",
                   encoding="utf-8")
    a = FakeAdapter({"note": None})
    monkeypatch.setattr(dn, "_build_adapter", lambda p, m: (a, m))
    assert dn.main(["--model", "m", "--segments", str(seg), "--reconciled", str(rec), "--output", str(out)]) == 0
    assert len(a.prompts) == 1   # only the anchor failure was retried
    ids = [json.loads(l)["segment_id"] for l in out.read_text(encoding="utf-8").splitlines()]
    assert sorted(ids) == ["seg_p0050_s0001", "seg_p0050_s0002"]


def test_records_session_mode(tmp_path, monkeypatch):
    seg, rec, out = tmp_path / "s.jsonl", tmp_path / "r.jsonl", tmp_path / "o.jsonl"
    seg.write_text(json.dumps({"segment_id": "seg_p0050_s0001", "latin_text": "L.",
                               "translation_history": [{"english": "E text."}]}) + "\n", encoding="utf-8")
    rec.write_text(json.dumps({"segment_id": "seg_p0050_s0001", "model_called": True,
                               "decision": "d"}) + "\n", encoding="utf-8")
    a = FakeAdapter({"note": None})
    monkeypatch.setattr(dn, "_build_adapter", lambda p, m: (a, m))
    assert dn.main(["--model", "m", "--segments", str(seg), "--reconciled", str(rec),
                    "--output", str(out)]) == 0
    assert json.loads(out.read_text(encoding="utf-8").splitlines()[0])["slim"] is False


class SeqAdapter:
    """Returns the payloads in order, then repeats the last one."""
    last_usage = {"total_cost_usd": 0.5}

    def __init__(self, payloads):
        self.payloads, self.n = payloads, 0

    def complete_text(self, prompt):
        p = self.payloads[min(self.n, len(self.payloads) - 1)]
        self.n += 1
        return json.dumps(p)


NOTE = {"latin_anchor": "Glastoniæ", "anchor": "to Glastonbury", "note": "Dative."}


def test_retry_stops_at_first_non_null():
    a = SeqAdapter([{"note": None}, {"note": None}, NOTE])
    r = dn.draft_unit_retrying_null(a, unit(), max_attempts=3)
    assert r["status"] == "ok" and r["attempts"] == 3 and a.n == 3
    a = SeqAdapter([{"note": None}, NOTE, NOTE])
    r = dn.draft_unit_retrying_null(a, unit(), max_attempts=3)
    assert r["status"] == "ok" and r["attempts"] == 2 and a.n == 2
    assert r["attempts_cost_usd"] == 1.0   # summed over both calls


def test_retry_is_capped_and_a_persistent_null_stays_null():
    a = SeqAdapter([{"note": None}])
    r = dn.draft_unit_retrying_null(a, unit(), max_attempts=3)
    assert r["status"] == "null" and r["attempts"] == 3 and a.n == 3


def test_default_is_one_call_and_non_null_is_never_retried():
    a = SeqAdapter([{"note": None}, NOTE])
    assert dn.draft_unit_retrying_null(a, unit())["attempts"] == 1 and a.n == 1
    a = SeqAdapter([{"anchor": "nowhere", "note": "x"}, NOTE])   # anchor failure: not a null
    r = dn.draft_unit_retrying_null(a, unit(), max_attempts=3)
    assert r["status"] == "anchor_not_found" and a.n == 1


def test_main_max_attempts_flag(tmp_path, monkeypatch):
    seg, rec, out = tmp_path / "s.jsonl", tmp_path / "r.jsonl", tmp_path / "o.jsonl"
    seg.write_text(json.dumps({"segment_id": "seg_p0050_s0001", "latin_text": "Glastoniæ.",
                               "translation_history": [{"english": "E to Glastonbury text."}]}) + "\n",
                   encoding="utf-8")
    rec.write_text(json.dumps({"segment_id": "seg_p0050_s0001", "model_called": True,
                               "decision": "d"}) + "\n", encoding="utf-8")
    a = SeqAdapter([{"note": None}, {"note": None}, NOTE])
    monkeypatch.setattr(dn, "_build_adapter", lambda p, m: (a, m))
    argv = ["--model", "m", "--segments", str(seg), "--reconciled", str(rec), "--output", str(out)]
    assert dn.main(argv + ["--max-attempts", "3"]) == 0
    r = json.loads(out.read_text(encoding="utf-8").splitlines()[0])
    assert r["status"] == "ok" and r["attempts"] == 3


def test_parse_checks_latin_anchor_when_latin_given():
    en, la = "Arviragus gave to Glastonbury, twelve.", "Arviragus dedit Glastoniæ duodena, Glastoniæ."
    def raw(la_anchor):
        return json.dumps({"latin_anchor": la_anchor, "anchor": "to Glastonbury", "note": "x"})
    assert dn.parse_result(raw("dedit Glastoniæ"), en, la)["status"] == "ok"
    assert dn.parse_result(raw("dedit Glastoniæ"), en, la)["latin_anchor"] == "dedit Glastoniæ"
    assert dn.parse_result(raw("Glastoniæ"), en, la)["status"] == "latin_anchor_ambiguous"
    assert dn.parse_result(raw("Wellis"), en, la)["status"] == "latin_anchor_not_found"
    assert dn.parse_result(raw(""), en, la)["status"] == "latin_anchor_not_found"
    assert dn.parse_result(raw("Wellis"), en)["status"] == "ok"   # Latin not supplied: not checked
    bad_en = json.dumps({"latin_anchor": "Wellis", "anchor": "nowhere", "note": "x"})
    assert dn.parse_result(bad_en, en, la)["status"] == "anchor_not_found"   # English checked first


def test_prompt_asks_for_both_anchors():
    p = dn.build_prompt(unit())
    assert '"latin_anchor"' in p and "copied EXACTLY from the LATIN" in p
