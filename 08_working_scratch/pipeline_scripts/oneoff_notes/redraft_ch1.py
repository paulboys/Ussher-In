import sys, json, shutil
from pathlib import Path
sys.path.insert(0, r"C:\Users\User\Documents\UssherIn\08_working_scratch\pipeline_scripts")
import draft_translator_notes as dn
from translation_adapters import SLIM_CLI_ARGS
R = dn.ROOT / "04_translation_work/ab/antiquitates_ch1/reconciled"
SEG = dn.ROOT / "03_segmented_text/part1/segments_sentences_xpage_reconciled_ch1.jsonl"
FIX = {
 "seg_p0032_fn_003": "Grammar correction: in 'apud quem' the relative pronoun quem is MASCULINE and refers to the author Francis Godwin, not to his work. Say only what is true: the editor's 'where' renders 'in whom', that is, in Godwin's text. Do not say quem points to the cited work.",
 "seg_p0038_fn_006": "Grammar correction: Petro and Paulo here are ABLATIVE, glossing the body's 'ab apostolis Petro et Paulo' (ab takes the ablative); they are NOT dative. 'sc.' is scilicet. Do not call the case dative. At most two sentences.",
 "seg_p0043_s0006": "Grammar correction: lotos and myrtus are the nominative SUBJECTS of the single verb amat; aquas and littora are its accusative OBJECTS. The English ellipsis 'or the myrtle the shores' reflects that one verb serving both clauses. Do not call 'lotos aquas' or 'littora myrtus' 'object pairs'.",
 "seg_p0043_s0009": "Correction: the pronoun illo in 'eodem cum illo vixit seculo' refers back to Plutarchum, named earlier in the same sentence; it does NOT lack an expressed referent. You may say the English makes this explicit; do not say it has no referent.",
}
adapter, model = dn._build_adapter("anthropic", "claude-opus-4-8"); adapter.extra_cli_args = SLIM_CLI_ARGS
us = {u["segment_id"]: u for u in dn.load_units(SEG, R / "reconciled_opus48.jsonl", "seg_p0032", "seg_p0046")}
rows = []
for sid, fix in FIX.items():
    u = us[sid]; orig = dn.build_prompt
    extra = "\nEDITOR'S CORRECTION (authoritative; the note MUST satisfy it; a note is required for this unit, do not return null):\n" + fix + "\n"
    dn.build_prompt = lambda unit, _o=orig, _e=extra: _o(unit) + _e
    try:
        for attempt in (1, 2, 3):
            r = dn.draft_unit(adapter, u, "claude-opus-4-8")
            if r["status"] == "ok": break
    finally:
        dn.build_prompt = orig
    r.update(model=model, slim=True, attempts=attempt, correction=fix)
    rows.append(r); print(sid, r["status"], "attempts", attempt, flush=True)
(R / "translator_notes_redraft.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
shutil.copy(R / "translator_notes_reviewed.jsonl", R / "translator_notes_reviewed.jsonl.bak_before_redraft")
cur = [json.loads(l) for l in (R / "translator_notes_reviewed.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
new = {r["segment_id"]: r for r in rows if r["status"] == "ok"}
out = []
for c in cur:
    n = new.get(c["segment_id"])
    out.append({**n, "reviewed": "redrafted", "superseded_note": c.get("note"), "superseded_anchor": c.get("anchor")} if n else c)
(R / "translator_notes_reviewed.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8", newline="\n")
print("merged", len(new), "of", len(rows))
for r in rows: print('\n',r['segment_id'],'\n',r.get('note'))
