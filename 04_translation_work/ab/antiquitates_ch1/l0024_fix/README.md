# Chapter 1: restoring the dropped Latin line p0034_body_l0024 (30 November 2026)

## What went wrong

`p0034_body_l0024` ("nos Christi ﬁdem, illa Gildæ satis indicant; “Interea") was left
`review_status: draft` on a page whose page-level status was `locked`. Segmentation takes
locked lines only and gave no warning. Unit `seg_p0034_s0002` therefore joined "Britan-" to
"glaciali" ("Britanglaciali"), lacked the clause introducing the Gildas quotation and its
opening quote mark, and went through translation, judging, reconciliation, notes and both
Edition B PDFs in that form.

In a scan of the 115 Elrington pages with locked lines, this was the only unlocked body line
with text on a chapter page. Three others are in the front matter (p0025 l0002, p0029 l0018,
p0030 l0008). `p0032_fn_007` is an empty draft stub.

## One observation for the evaluation paper

Seven MQM judge runs scored the defective unit (six on the candidates, one Gemini run on the
reconciled text). One reported a minor issue, on a different phrase. None reported the
garbled "Britanglaciali" or the broken opening. This is a single case; it does not show how
often judges miss source-text defects. Earlier records are in `superseded/`.

## What was redone, for this unit only

| Step | Models | Result |
|---|---|---|
| Line locked in the annotator | Paul | only that field changed on the page |
| Candidates (one page call each) | Opus 4.8, Gemini 3.1 Pro, GPT-6.1-Sol | appended as new history versions |
| Six cross-family judge calls | same | Opus on GPT: 1 minor; other five: no issues |
| Merge | none | only this unit's records changed |
| Reconcile (slim) | Opus 4.8 | base opus48, confidence high, needs_human false |
| Gemini MQM on reconciled text | Gemini 3.1 Pro | 100, no issues (this judge is lenient) |
| Footnote markers q, r, s | Sonnet 5.5 | placed; sequence check 0 issues |
| Hand edits | Paul | three; see `../reconciled/human_edits.md` H-08 |
| Layout | mechanical | no model call |
| Translator's note | Opus 4.8 draft rated wrong by Gemini; replaced by a hand note | Gemini: accurate |
| Edition B and notes PDFs | none | 39 and 46 pages, page check ok, 52 notes |

No Latin specialist has reviewed the new English or note.

## Method details

- **Candidate runs:** each candidate file was copied without the p0034 units
  (seed-and-skip), the original range 32–45 was run so only p0034 was called, and only
  `seg_p0034_s0002` was spliced back. The other p0034 translations were discarded; they are
  kept in `p0034_records_*.jsonl`.
- **Opus candidate reply:** the Claude CLI session wrote its JSON to
  `p0034_translation.json` in the repository root instead of returning it, overwriting a
  tracked file (restored with git). The saved reply (`opus48_agent_written_p0034.json`) was
  passed through the translator's own record code without a second model call, so the record's
  timestamp is that of the replay. The session transcript showed one read, of
  `p0047_translation.json` (another page), and no read of a chapter 1 translation.
- **Prompt difference:** the first Opus candidate (June 2026) predates later changes to the
  prompt module. The new Opus draft uses the current `ussher_v5`, as the Gemini and GPT
  candidates did.
- **Judge files:** each new record sits in the old record's position; other lines are
  unchanged. The `.summary.json` files were recomputed and now name the judge model of the
  rerun. For the two older files in `antiquitates_ch2/mqm/`, that field was absent before.
- **Not rerun:** the MQM experiment files `antiquitates_ch2/mqm/planted/*` and
  `harvest_divergences.jsonl` use the earlier Latin and are left as they were.
- **Not applied:** re-running the note check also re-rated three other chapter 1 notes whose
  stored Gemini verdicts belong to earlier wording of those notes. All three current notes
  were rated accurate (`gemini_rechecks_not_applied.jsonl`). The stored records were left as
  they were.
- **Edition A** (`antiquitates_ch1_A`) was not rebuilt and still lacks the line.
- **Latinist review sample:** regenerated; its three outputs are identical with the old and
  new inputs.

## Guards added

- `translate_sentences.py` stops, before any model call, if a body line with text is not
  locked (`--allow-unlocked` overrides and records the skipped lines).
- `sentence_segment.py` lists such lines in its smoke-test output.
- The annotator warns on save when a locked page still has unlocked lines or footnotes.
