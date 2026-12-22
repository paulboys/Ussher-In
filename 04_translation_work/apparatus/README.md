# Apparatus: reference log

One row per reference in chapters 1–4: footnotes, quotations in the body text, verse, and body
passages that name a source. The plan is in `07_documentation/APPARATUS_PLAN.md`.

- **`reference_log.csv`:** the log. Open it in Excel and save as **CSV UTF-8**, so Greek and æ
  survive. The file is UTF-8 with BOM.
- **Built by** `08_working_scratch/pipeline_scripts/apparatus_inventory.py` (no model calls) from the
  locked annotation pages and the reconciled segment files. Tests:
  `08_working_scratch/tests/test_apparatus_inventory.py`.

```
python 08_working_scratch/pipeline_scripts/apparatus_inventory.py            # chapters 1-4
python 08_working_scratch/pipeline_scripts/apparatus_inventory.py --chapters 1 --dry-run
```

## First build (2 December 2026)

612 rows. Every row is `todo` except the four Bible quotations already settled by hand in
`08_working_scratch/phase3b/ch1_scripture_source_inventory.md`, which are `verified`.

| Chapter | Footnotes | Quotations (incl. verse) | Body citation candidates | Total |
|---|---|---|---|---|
| 1 | 64 | 56 | 23 | 143 |
| 2 | 55 | 54 | 30 | 139 |
| 3 | 77 | 56 | 45 | 178 |
| 4 | 38 | 79 | 35 | 152 |

The one empty footnote, `p0032_fn_007` (a draft stub), is left out.

## Chapter 1 footnotes (19 December 2026)

Traced: 81 rows for 64 footnotes (11 were split): 72 `located`, 3 `todo`, 6 `dropped`. The review list is
`07_documentation/APPARATUS_CH1_REVIEW.md`. `located` means the passage was found in an online text;
`verified` is left for Paul. The log now has 636 rows.

## Abbreviations

`abbreviations.csv` is the one list of abbreviations for the whole *Antiquitates* (series such as PL, PG, CSEL,
Loeb). The PDF exporter prints it, with a short note on the conventions of the added brackets, on the page after
the title page of every build. When a bracket uses a new series, add a row here; a test checks that every series
cited in chapter 1's brackets is listed.

## Where the sources came from

`sources.csv` has one row for each scan, online text or catalogue relied on for chapter 1: which edition and
copy, the web address, when it was read, which references it supports (`used_for` holds `ref_id`s from the log),
and what was not read. For a PDF kept on disk it also gives the size and a SHA-256 fingerprint, so the same file
can be recognised later. It is a working record and is not part of the translation PDFs.

- Sources seen only in search results or general library searches are described in the log's `evidence` column,
  not listed here.
- The PDFs themselves are too large for git, so only this record of them is kept there.
- Add a row whenever a new source is used. Unlike the log, no script rewrites this file.

## Rules for editing by hand

- **Re-running is safe.** The script keeps every row already in the log and never changes your
  columns. It refreshes only the helper columns (`chapter`, `et_vol_page`, `location`,
  `segment_id`, `line_ids`, `context`, `source_check`) and appends rows for new references.
- **Don't delete a row.** If it isn't a reference, set `status` to `dropped`; a deleted row comes back
  on the next run.
- **Splitting a footnote that cites several works:** copy the row, then rename the copies
  `<ref_id>.1`, `.2`, … and cut `ussher_citation` down to each part. The original id must go, or it
  stays as well. The split rows count as the original.
- **`source_check`:**
  - `ok`: unchanged since the row was made.
  - `latin_changed`: the Latin was edited in the annotator since then. Check the row, then clear
    `source_sha` to accept the new text.
  - `source_missing`: the footnote or quotation is gone (for example, a quote mark was corrected and
    the quotation now has a different id). Mark the old row `dropped` once its work is carried over.

## Columns

| Column | Contents |
|---|---|
| `ref_id` | Footnote id (`p0033_fn_003`). Body rows use the first line id plus `.q1`, `.q2` (quotations starting on that line), `.v` (verse run) or `.c` (citation wording). |
| `chapter`, `et_vol_page` | Chapter; Elrington vol. v printed page (from the running header; p0032 has none and is inferred as 11) |
| `location` | `footnote` or `body` |
| `type` | `citation`, `quotation`, `allusion`, `back_ref` (Ibid., Id., or a bare locator such as "cap. 72." that points to a work named elsewhere), `gloss`, `variant` ("al. …"), `cross_ref` (to Ussher's own text, "Vid. supra …"). Blank = for a person to decide. |
| `ussher_citation` | The text as printed in Elrington: the footnote, or the quoted words (line breaks joined) |
| `ussher_1639` | The same reference in the 1639 edition, once checked |
| `work_class` | `scripture`, `classical`, `patristic`, `insular_medieval`, `later_medieval`, `early_modern`, `manuscript` |
| `author_work`, `locator` | Identified author and work; book, chapter, section |
| `modern_edition`, `migne_ref` | Edition with page and line; PL/PG volume and column |
| `ussher_edition`, `evidence` | The edition or manuscript Ussher likely used, and how that was identified |
| `finding` | `none`, `ocr_error`, `translation_error`, `ussher_variant`, `editor_change` |
| `status` | `todo` → `located` → `verified`, or `dropped` |
| `checked_by`, `checked_date`, `notes` | Who checked it, when; anything else |
| `segment_id`, `line_ids` | The translation unit(s) and body lines; for a footnote, the line it is anchored to |
| `context` | For a quotation, about 100 characters either side with the quotation as `[...]`; for a footnote, its anchor line with `[^]` where the marker sits |
| `prefill` | What the script proposed and why (e.g. "type from annotator kind 'citation'", "may continue the previous quotation (between them: 'inquit,')") |
| `source_sha`, `source_check` | Fingerprint of the source text when the row was made; see above |

## What the script proposes (always to be confirmed)

- **Footnote type:** from the annotator's `kind` in chapter 1, the only chapter where it was sorted;
  in chapters 2–4 by pattern. "al." becomes `variant`, and Ibid./Id. or a bare locator becomes
  `back_ref`, in every chapter.
- **Body quotations:** text between quote marks, curly or straight (the OCR mixes them). Two
  quotations separated only by a short phrase without sentence punctuation (`“…,” inquit, “…”`) are
  flagged "may continue the previous quotation"; they stay separate rows. A quotation whose marks
  don't pair up is flagged "unbalanced" (one each in chapters 3 and 4).
- **Body citation candidates (`.c`):** lines with wording such as "libro", "capite", "in chronico",
  "lib. 2.", grouped when consecutive. Many are genuine references named in the text; some only
  repeat a source already given in a footnote. Drop those.
- **`work_class`:** `scripture` when a footnote opens with a Bible book and a chapter or verse;
  `manuscript` when it says "MS.".
- **`ussher_edition`:** an edition the footnote itself names ("edit. Londini ann. 1607",
  "ed. Coteler."). The evidence column says to check 1639, because the 1847 editors may have
  updated some references.
