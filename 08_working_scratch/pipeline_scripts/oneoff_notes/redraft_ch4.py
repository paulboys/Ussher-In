import sys, json, shutil
from pathlib import Path
sys.path.insert(0, r"C:\Users\User\Documents\UssherIn\08_working_scratch\pipeline_scripts")
import draft_translator_notes as dn
from translation_adapters import SLIM_CLI_ARGS
R = dn.ROOT / "04_translation_work/ab/antiquitates_ch4/reconciled"
SEG = dn.ROOT / "03_segmented_text/part1/segments_sentences_xpage_reconciled_ch4.jsonl"
FIX = {
 "seg_p0085_s0001": "The printed English now reads 'Timothy' (the anglicised form, Paul's disciple, as everywhere else in this chapter). 'Eluanus', 'Medwinus', 'Faganus', 'Derwianus' and 'Eleutherus' keep Latinate forms, and 'Aaron' is the same in Latin and English. Do NOT claim that every name is Latinate or that none is anglicized. Say only which names keep Latin stems, that Timotheo is given as Timothy, and that Eleutherum could equally be given as 'Eleutherius'.",
 "seg_p0085_s0003": "Grammar correction: Catholico is ablative singular masculine and agrees in form with the nearest noun baptismo; fide is feminine. An adjective with two nouns of different gender may agree with the nearest noun and apply to both. Do NOT say it qualifies baptism alone, and do NOT say 'catholic faith and baptism' is wrong. Say only that it agrees in form with baptismo, may qualify both nouns, and that the English follows the nearest noun ('the faith and catholic baptism').",
 "seg_p0086_fn_001": "Editor's reading (authoritative): al. marks a variant reading. Other manuscripts of Bede's Chronicle read impetrat ('he obtains'), which is the reading of the modern standard text; Ado of Vienne's Chronicle reads petiit ('he asked'). Say this and nothing more about the abbreviation; do NOT expand al. into alias, aliter or alii.",
 "seg_p0089_s0002": "Correction: the English reads cum in 'cum Judaeis scandalizatus' as 'along with' (accompaniment); 'like' (resemblance) is the alternative. Say only that the English chooses 'along with' and that 'like' is the alternative. Do NOT say either reading is required and do NOT argue from history.",
}
adapter, model = dn._build_adapter("anthropic", "claude-opus-4-8"); adapter.extra_cli_args = SLIM_CLI_ARGS
us = {u["segment_id"]: u for u in dn.load_units(SEG, R / "reconciled_opus48.jsonl", "seg_p0085", "seg_p0100")}
rows = []
for sid, fix in FIX.items():
    u = us[sid]; orig = dn.build_prompt
    extra = "\nEDITOR'S CORRECTION (authoritative; the note MUST satisfy it):\n" + fix + "\n"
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
cur = [json.loads(l) for l in (R / "translator_notes_reviewed.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
new = {r["segment_id"]: r for r in rows if r["status"] == "ok"}
out = []
for c in cur:
    n = new.get(c["segment_id"])
    out.append({**n, "reviewed": "redrafted", "superseded_note": c.get("note"), "superseded_anchor": c.get("anchor")} if n else c)
(R / "translator_notes_reviewed.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8", newline="\n")
print("merged", len(new), "of", len(rows))
for r in rows: print('\n', r['segment_id'], '\n', r.get('note'))
