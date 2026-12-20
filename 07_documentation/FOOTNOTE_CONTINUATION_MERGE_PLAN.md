# Plan: merge multi-line footnotes into one footnote field

## Context

Gemini OCR emits each *printed line* of a footnote as its own entry. Only the
first line carries the marker letter, so the converter turns every
continuation line into an extra unanchored footnote (`marker_id ""`,
`body_line_id ""`, `marker_number` 7, 8, 9 …). Paul has been fixing this by
hand on p0118/p0119: append the continuation text to the anchored footnote's
`text_gold` with `\n`, keep line-end hyphens, delete the orphans, and put the
signature "VOL. V. H" in `regions.catchword`.

Measured state (2026-11-22, all 552 annotation pages):
- 97 locked (p0016–p0119), 455 draft. All pages are already OCR'd. Most were
  seeded by June batch runs; the UI's OCR button was used once on
  2026-11-22, for p0118. So the existing draft pages need a one-time
  fix-up. The prompt and converter changes protect future OCR runs only.
- 157 draft pages carry 376 orphan footnotes. The other 298 draft pages
  have no split footnotes and won't be touched.
- Rule evidence (locked pages p0016–p0119 only):
  - In 141 of 144 traceable hand merges, the orphan went to the **nearest
    preceding marker-bearing line in printed (marginalia `seq`) order**. The
    3 exceptions were not continuation merges.
  - Auto-merged text equals Paul's `text_gold` for 103 of 109 footnotes on
    p0092–p0119.
  - 0 hand-anchored footnotes came from an OCR line with no marker, so no
    missed-marker case was seen.
  - These pages are where the rule came from, so this checks the output
    format; it is not an independent test.

## Root cause

- `08_working_scratch/pipeline_scripts/ocr_prompts.py`:
  - `LAYOUT_RULES` (154-164) says "One JSON line entry per physical line; do
    NOT join wrapped lines".
  - `OUTPUT_CONTRACT` (166-191) asks for an anchor index only on marginalia,
    so every footnote line arrives with `marginalia_anchor_index: null`.
  - Nothing covers continuation lines, unreadable markers, two-column note
    blocks, or printer's signatures.
- `08_working_scratch/pipeline_scripts/pilot_to_phase3b.py` (`convert_record`,
  called by the UI's OCR button `annotation_ui.py:697-710` and by
  `batch_ocr_missing_pages.py:229-242`):
  - `_coalesce_marginalia_groups` (149-205) only merges fragments with
    **integer** anchors, so with `null` anchors every line becomes its own
    footnote.
  - `_join_fragments` (208-220) joins with a space and removes hyphens. That
    is the old p0023–p0083 style; p0092+ uses `\n` and keeps hyphens.
  - `EDITIONS_WITHOUT_MARGINALIA` (85) is defined but unused.
  - Signatures: Gemini split p0118's signature into a footnote line
    "VOL. V." and a catchword "H".
- `seed_annotations_from_raw_ocr.py` is a legacy seeder outside this path; no
  change.

## Decisions (Paul, 2026-11-22)

- **Join style:** `\n` with line-end hyphens kept, as on p0119.
- **Cross-page continuations** (unmarked lines at the top of a footnote
  block, e.g. p0144 "tur "in Britannia…" finishing p0143 note *m*): append
  them to the previous page's last footnote. Reason: `translate_segments.py`
  (108-128) only translates anchored footnotes.
- **`text_ocr_original`:** the joined OCR text. It matches `text_gold` on
  unreviewed pages (only 6 draft footnotes differ, all on p0001/p0023,
  neither of which is in the fix set).
- **UI:** a "Merge into" control on unanchored footnote cards.
- **Gemini:** a 3-page scratch test is approved (3 calls, scratch output
  only).

## Implementation

### 1. Shared grouping logic (`pilot_to_phase3b.py`)

Add pure helpers, used by both the converter and the fix-up script:
- `is_signature_line(text)`: matches `^\s*VOL\.\s*[IVXL]+\.?(\s+[A-Z](\s?[A-Z])?)?\s*$`.
  This covers "VOL. V.", "VOL. V. H", "VOL. V. C C".
- `is_gathering_mark(text)`: matches a bare "H" or "C c" catchword line, so
  it can be folded into the signature to make "VOL. V. H".
- `group_footnote_lines(lines)`: walks lines in printed order.
  - A line with a non-empty `marker_id` (including `?`) starts a group.
  - An unmarked line joins the current group.
  - Unmarked lines before the first marked line form one group with
    `continues_previous_page=True`.
  - Signature lines are excluded.
- `join_lines(parts)` returns `"\n".join(parts)`, verbatim.
- `marker_order_anomaly(markers)`: true when the letters are not ascending
  (allowing a z→a wrap). This is the two-column suspicion.

### 2. Converter (`convert_record` / `_build_footnotes`)

- When `edition in EDITIONS_WITHOUT_MARGINALIA` (1847), use
  `group_footnote_lines` + `join_lines`. The 1687 integer-anchor path stays
  as is, so the existing tests still apply.
- Footnote fields:
  - `text_gold` = `text_ocr_original` = the joined text.
  - `source_marginalia_line_ids` = every line in the group (already done at
    line 296).
- Leading group: one unanchored footnote with `notes` = "Continues the last
  footnote of the previous page (auto-detected); run
  merge_footnote_continuations.py for this page".
- Marker `?`: a separate unanchored footnote with `notes` = "OCR could not
  read this footnote's marker".
- Signature lines are routed to `regions.catchword` before regions are
  built. A bare gathering-mark catchword on the same page is folded in, so
  p0118 gives one line "VOL. V. H".
- Print stderr warnings for marker-order anomalies, in the same style as the
  existing unmatched-sentinel warning (271-277).

### 3. Prompt (`ocr_prompts.py`)

Keep the per-line schema and add no new fields. Extend `LAYOUT_RULES` and the
`marker_id` description in `OUTPUT_CONTRACT`:
- A footnote that wraps onto several printed lines: emit each printed line in
  reading order. Only the first line carries `marker_id`; continuation lines
  get `marker_id=''`.
- If the first footnote lines on the page finish a note from the previous
  page, emit them first with `marker_id=''`.
- If a footnote's first line has a marker that can't be read, use
  `marker_id='?'`, never `''`.
- Two-column footnote blocks: read the left column top to bottom, then the
  right. That is the order seen in 3 of the inspected pages, and the order
  the merge rule needs.
- A printer's signature at the page foot ("VOL. V." plus a gathering letter)
  is ONE line with `region='catchword'` and is never a footnote.

### 4. Batch fix-up script (new: `08_working_scratch/phase3b/scripts/merge_footnote_continuations.py`)

Operates on the annotation JSON directly. The original pilot records are
gone, because `part1_pilot_ocr.json` is replaced on every run.

- **CLI:** `--start-page --end-page [--apply] [--report PATH]`. Dry-run is the
  default.
- **Pages:** follows annotation order via `annotation_ui._annotation_paths`.
- **Skips:**
  - any page whose `meta.review_status == "locked"`;
  - any locked footnote;
  - non-1847 pages (p0001).
- **Minimal edits per page**, so any edits Paul already made to draft
  footnotes survive:
  - An orphan footnote is one with an empty `marker_id`, an empty
    `body_line_id`, and an unmarked source line.
  - Each orphan's target is found by `group_footnote_lines` over
    `regions.marginalia`.
  - Append the orphan's `text_gold` and `text_ocr_original` to the target
    with `\n`, extend the target's `source_marginalia_line_ids`, then delete
    the orphan.
- **Signature orphans:** delete the footnote and put the text in the
  catchword, folded together with a gathering mark if one exists.
- **Leading group (cross-page):** append it to the footnote on the previous
  page that holds that page's last non-signature marginalia line, and add a
  note "continues on pNNNN". Both pages get edit-log entries. If the previous
  page is locked, keep the lines as one flagged unanchored note instead.
- **After edits:** renumber `marker_number` the same way JS
  `renumberFootnotes` does (anchored by body position, then orphans), sync
  body `markers[].number`, then call `annotation_ui._stamp_seq`.
- **Edit log:**
  - Reuse `annotation_ui._diff_payloads`, setting each entry's `reviewer` to
    `auto:merge_footnote_continuations`.
  - Write with `_append_edit_log` and `_write_payload_atomic`.
  - `annotation_ui` is safe to import because `app.run` sits behind
    `__main__`.
- **Idempotent:** a second run finds no orphans to act on.
- **Report (markdown + JSON):**
  - per-page actions;
  - flagged pages: 13 with marker-order anomalies (e.g. p0399, p0459);
  - 12 marginalia lines containing an inline `^x` (two notes on one OCR
    line), listed only;
  - p0474's short leading lines ("originem", "dederunt"), flagged for a
    look;
  - totals.
- **Expected dry-run totals:** about 354 merges, 17 cross-page lines on 5
  pages, 4 signatures, 157 pages, 0 locked pages touched.

### 5. UI "Merge into" control

- **`ui/static/annotation_ui.js` → `buildFootnoteCard` (996-1099):** for
  unanchored cards, add a `<select class="merge-target">` listing the page's
  other footnotes plus a Merge button.
  - The preset target comes from `likelyMergeTarget(fn)`: take the card's
    first source line in `regions.marginalia`, walk back to the nearest
    marked line, and pick the footnote whose `source_marginalia_line_ids`
    contains that line. Fall back to the card above.
  - The handler follows the Delete handler (1081-1096): snapshot, join
    `text_gold` and `text_ocr_original` with `\n`, concatenate source ids,
    splice, `renumberFootnotes()`, `pushUndo` restoring both footnotes,
    `renderAll()`.
- **`annotation_ui.py` → `_FOOTNOTE_DIFF_FIELDS` (283-290):** add
  `text_ocr_original` and `source_marginalia_line_ids` so merges show up in
  the edit log.
- Small CSS addition in `ui/static/annotation_ui.css`.

### 6. Docs

- `ocr_cer.py` docstring (28-33): the prefix-aligned workaround covers
  footnotes hand-merged before this change. Converter- and fix-up-merged
  footnotes carry the joined OCR text, so the naive row is exact for them.
  No change to the metric code.
- `08_working_scratch/phase3b/annotations/ANNOTATION_GUIDELINE.md`: replace
  the outdated `[fnNN|marker]` section with a short statement of the
  convention (`\n` + hyphens kept, signature → catchword, cross-page →
  previous page's note).
- The whitepaper draft is not edited. I'll flag `whitepaper/draft.md:135`
  for Paul instead.

## Verification

1. **Unit tests** (`08_working_scratch/tests/`, pytest):
   - `test_pilot_to_phase3b.py`, new 1847 cases:
     - a record modelled on the current p0118 pilot record gives 6
       footnotes; i/k/m are joined with `\n`, all lines are in the source
       ids, there are no orphans, and the catchword is "VOL. V. H";
     - leading unmarked lines give one flagged note;
     - `?` gives a separate unanchored note;
     - out-of-order markers produce a warning;
     - existing 1687 tests still pass.
   - New `test_merge_footnote_continuations.py`:
     - fixtures are the git-HEAD (buggy) p0118 and p0119; the result must
       equal Paul's locked footnote texts, with any residual difference
       limited to his own text edits;
     - idempotence;
     - a locked page is skipped;
     - cross-page append between two synthetic pages, with the
       locked-previous-page fallback;
     - signature → catchword.
2. **Dry run** over p0120–p0567, compared with the expected totals above.
   Paul spot-checks p0143/p0144, p0186, p0247, p0399, p0459 and p0474 in
   the report before anything is applied.
3. **Before `--apply`:**
   - Close the annotation UI. The p0118 log shows a browser save landing 6 s
     after a re-OCR, carrying pre-OCR content.
   - Paul's uncommitted p0113–p0119 work should be committed first (by Paul,
     or by me on request) so the fix-up is a separate, revertible commit on
     `private-main`.
   - Run `marker_sequence_check.py --start-page 120 --end-page 567` and keep
     the output.
4. **Apply, then:**
   - re-run the dry run and expect 0 actions;
   - recount orphans on draft pages and expect only the flagged pages;
   - re-run `marker_sequence_check.py` and expect no new issues (the fix
     never changes `marker_id`s);
   - `ocr_cer.py` numbers should be unchanged, since only locked pages are
     scored.
5. **UI:**
   - start `python 08_working_scratch/phase3b/scripts/annotation_ui.py`
     (127.0.0.1:5000);
   - open p0144 and p0143 and check the merged notes;
   - on a flagged page, use "Merge into", Save, check the `edits.jsonl`
     entries, and check that undo works.
6. **Gemini scratch test** (3 calls):
   - Run `pilot_ocr.py --pdf "00_source_pdf/JamesUssher_Britannicarum ecclesiarum antiquitates_Part1.pdf" --part part1 --ocr-engine gemini --edition 1847_elrington_todd --output-root <scratchpad>/ocr_test`
     once each for pages 118, 144 and 399.
   - Before running, read `pilot_ocr.py` (224-318) to confirm nothing is
     written outside `--output-root`.
   - Convert each record in memory with `convert_record` and check:
     - p0118 matches the locked footnote texts (allowing for Paul's own
       edits), with one catchword line;
     - p0144's leading lines are emitted first, unmarked;
     - p0399 comes back in column order.
   - On a 429, stop and report; don't retry in a loop.
