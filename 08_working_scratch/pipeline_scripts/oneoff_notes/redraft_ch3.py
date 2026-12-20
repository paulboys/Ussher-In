import sys, json, shutil
from pathlib import Path
sys.path.insert(0, r"C:\Users\User\Documents\UssherIn\08_working_scratch\pipeline_scripts")
import draft_translator_notes as dn
from translation_adapters import SLIM_CLI_ARGS
R = dn.ROOT / "04_translation_work/ab/antiquitates_ch3/reconciled"
SEG = dn.ROOT / "03_segmented_text/part1/segments_sentences_xpage_reconciled_ch3.jsonl"
FIX = {
 "seg_p0069_s0002": "Correction: York is British in this passage; do NOT say York and Evreux 'prove really Gallic'. The passage's point is that Taurinus, said to be bishop of York, was really bishop of Evreux in Gaul. Say only that the abbreviated 'Cantu' (episcopus Cantu) is read in the English as Canterbury (Cantuariensis), an editorial reading, and that Ussher goes on to identify this Eutropius with the bishop of Saintes in Gaul.",
 "seg_p0070_s0001": "Grammar correction: in 'cujus ipse in epistola ad Romanos meminit' the subject ipse is Paul himself (author of the Epistle); the relative cujus is Lucius, whom Paul mentions. ipse cannot be Lucius. Say only what is true about how the English makes this explicit; do not suggest ipse could point back to Lucius.",
 "seg_p0073_fn_007": "The printed English now reads 'The same author, year 159, section 8, and year 166, section 2.' Editor's reading: 'ann.' is anno, 'year' (not 'Annals'), by parallel with the citations 'Baron. ann. 162. sec. 2' and 'annal. tom. 2. ann. 166. sec. 2' elsewhere in this chapter; 'Id.' is idem, the same author as the preceding citation. A note is required: explain the reading of 'ann.' and 'Id.', noting it is by parallel with those citations.",
 "seg_p0074_fn_002": "Grammar correction: 'Augustae' in 'Augustae Vindelic.' is the LOCATIVE (the form is also genitive/dative singular of Augusta), 'at Augusta Vindelicorum'; it is NOT an ablative. 'Vindelic.' abbreviates Vindelicorum. The English gives the modern name Augsburg.",
 "seg_p0077_s0010": "Correction: the printed English reads 'Erfurt', the modern name. The Latin 'Erphordia' is a Latinised spelling (variant of Erfordia). Do NOT say the English follows the Latin spelling; say the English gives the modern name for the Latin Erphordia.",
 "seg_p0077_s0013": "Grammar correction: in 'si prima pars illius sit' the genitive 'illius' is a predicate genitive of possession: 'if the first part be his'. There IS a predicate. If you note anything, note that the parenthesis expresses a doubt whether the first part of the chronicle is Hermann's own. Do not say the clause lacks a predicate.",
 "seg_p0078_s0012": "Grammar correction: 'cum Beda et Mariano Scoto' stands inside the 'quod' clause and goes with 'referant' (they refer the accession and embassy to the same year, together with Bede and Marianus). Do not suggest it attaches to 'convenire'. If there is no real ambiguity, say what the English does with the phrase or return null.",
 "seg_p0079_fn_001": "Grammar correction: 'prioris' is the genitive singular of 'prior' (itself already a comparative adjective, 'former, earlier'), agreeing with 'partis'. 'Earlier part' as against 'first part'. Do NOT call 'prioris' the comparative of 'prior'.",
 "seg_p0081_fn_003": "Correction: do NOT say Stuart is older than Stewart (historically Stewart is the earlier Scottish spelling). Say only that the Latin 'Stuartum' gives the name in the Stuart spelling and the English keeps 'Stuart'.",
 "seg_p0081_s0002": "Grammar correction: 'melior' is itself the comparative of 'bonus'; 'meliorem' is its accusative singular feminine, agreeing with 'partem'. The sense is the better part by quality (the Romanized part), not the larger part by extent. Do NOT call 'meliorem' the comparative of 'melior'.",
 "seg_p0082_fn_012": "Correction: the printed English reads 'Nicholas Sander': the Latin 'Nicol.' is expanded to Nicholas and the surname is kept as 'Sander' (not anglicized to 'Sanders'). Do NOT say the name is kept in the Latin form 'Nicol. Sander.'. The title 'de visib. monarch.' is given as 'On the Visible Monarchy'; the print breaks off at 'lib.' with no number.",
 "seg_p0082_s0001": "Correction: 'cum' is taken as the preposition governing the ablative 'Beda': 'with Bede'. If 'cum' were the conjunction, 'Beda' would be the nominative SUBJECT ('since Bede affirms'), not 'he'. Check the actual Latin and state this accurately, without saying the conjunction reading would mean 'when he affirms'.",
 "seg_p0083_fn_002": "The printed English now reads 'Historia Britannica, book 8, chapter 4.': the title is given in Latin form. 'Britann.' is read as the adjective Britannica; the genitive Britannorum ('of the Britons') is also possible, so the expansion is the editor's choice. A note is required.",
 "seg_p0084_fn_006": "Correction: 'Britan.' could stand for the adjective Britannica or the genitive Britannorum ('of the Britons'); do NOT say 'Britonum' is required. The English gives the title in Latin form, 'Historia Britannica', as in the footnote 'Hist. Britann.' on p. 63 (seg_p0083_fn_002). Say the expansion is the editor's choice.",
}
adapter, model = dn._build_adapter("anthropic", "claude-opus-4-8"); adapter.extra_cli_args = SLIM_CLI_ARGS
us = {u["segment_id"]: u for u in dn.load_units(SEG, R / "reconciled_opus48.jsonl", "seg_p0069", "seg_p0085")}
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
cur = [json.loads(l) for l in (R / "translator_notes.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
new = {r["segment_id"]: r for r in rows if r["status"] == "ok"}
out = []
for c in cur:
    n = new.get(c["segment_id"])
    out.append({**n, "reviewed": "redrafted", "superseded_note": c.get("note"), "superseded_anchor": c.get("anchor")} if n else c)
(R / "translator_notes_reviewed.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out), encoding="utf-8", newline="\n")
print("merged", len(new), "of", len(rows))
for r in rows: print('\n', r['segment_id'], '\n', r.get('note'))
