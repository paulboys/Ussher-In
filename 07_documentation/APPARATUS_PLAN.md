# Apparatus plan: verifying Ussher's references, chapters 1–4

> **Private repository only.** This file quotes Dr Snoddy's guidance by name. Leave it out of any
> public export. Everything this plan produces (the reference log, scripts,
> corpus READMEs) is meant to be public-safe: facts and citations only.

*Written 2 December 2026 from Paul's source-access plan of the same date. Prices and access terms
were checked that day and will change.*

## Why

Before the translation can be published, three things are needed:

1. Finish the OCR review and translation of Part One (translated so far through chapter 4).
2. A scholarly classicist review (recruitment emails sent 30 November 2026).
3. Verify every footnote and reference.

This plan covers item 3, starting with chapters 1–4.

Dr Snoddy's guidance:

> "As far as apparatus goes, just chase down every reference and allusion you encounter to a modern
> scholarly reference text like Loeb or CCSL where possible, older reference works like Migne
> otherwise. It can add value if you can identify which early modern editions Ussher was using."

**Order of preference when citing:**

1. **Modern critical edition:** Loeb or CCSL, or a comparable series (CSEL, Sources Chrétiennes,
   Oxford Medieval Texts, MGH).
2. **Older reference work:** Migne, *Patrologia Latina* (PL) or *Graeca* (PG).
3. **Ussher's own edition:** where it can be identified, the early modern edition or manuscript he used.

## What the repo already has (checked 2 December 2026)

| Item | Where | State |
|---|---|---|
| Footnotes, Latin | `08_working_scratch/phase3b/annotations/page_pNNNN.json`, `footnotes[].text_gold` | 235 in chs 1–4 (65 / 55 / 77 / 38). 234 locked; `p0032_fn_007` is an empty draft stub. |
| Footnotes, English | `03_segmented_text/part1/segments_sentences_xpage_reconciled_ch1.jsonl`, `…_reconciled.jsonl` (ch2), `…_reconciled_ch3.jsonl`, `…_reconciled_ch4.jsonl`; units `seg_pNNNN_fn_NNN` | English is in the last `translation_history[].english` (`final_english` is empty). |
| Footnote type (`kind`) | same page JSONs | Sorted in ch1 only (mostly `citation`; 10 `gloss`, 4 `other`, 2 `cross_ref`). In chs 2–4 every footnote is `citation`, including glosses (`'i. e. …'`) and variant readings (`'al. …'`). |
| Citations in the body text | body lines, e.g. p0035 l0018–19 "Subdit Eusebius libro secundo historiæ ecclesiasticæ, capite tertio" | Lines with citation keywords: 8 / 17 / 24 / 10 in chs 1–4. |
| Quotations | body lines | Marked only by “ ” (some straight `"` mixed in); verse lines have `layout.block = "verse"`. The OCR has no italics. |
| Source precedent | `08_working_scratch/phase3b/ch1_scripture_source_inventory.md` | Ch1's 4 own-voice Bible quotations: Beza ×2, Tremellius–Junius, Vulgate. Jerome checked against PL 23. Ch2 has none; chs 3–4 not examined. |
| Citation checker | `08_working_scratch/pipeline_scripts/citation_validate.py` | Checks citation keywords and Bible books survive translation. No author/work lexicon. |
| Translator notes | `04_translation_work/ab/antiquitates_chN/reconciled/translator_notes_final_candidate.jsonl` | Not a home for sources: the drafting prompt forbids adding sources. 23 of 266 notes mention one; none gives an edition. |
| External texts | `09_analysis/external_corpora/` | No PL, MGH, Bede, Gildas or Vulgate text yet. |
| 1639 first edition | `00_source_pdf/Britannicarum ecclesiarum antiquitates_1639.pdf` (git-ignored) | Not yet compared with the Elrington footnotes. |

## Two things the footnotes show

**1. Many cited works have no Loeb, CCSL or Migne.** Baronius, Camden, Foxe, Polydore Vergil,
Selden and Canisius are early modern authors. For them the reference is the early modern edition
itself, and Ussher sometimes names it: "Camden. Britann. pag. 47, 48. edit. Londini ann. 1607";
"edit. Ingolstad. 1620"; "edit. Rom. ann. 1598"; "Menæis edit. Venet. ann. 1588".

**2. Some Elrington footnotes may not be Ussher's own.** `p0035_fn_004` cites "ed. Coteler.", that is
Cotelier's edition of the Apostolic Fathers. I believe it appeared in 1672, after Ussher died in 1656
(date to be confirmed). If so, the 1847 editors updated that reference. The 1859 *Notes and Queries*
writer also said Elrington is not exact to 1639. This is a hypothesis from one footnote. Comparing
each footnote with the 1639 edition will test it, and that comparison is needed anyway before saying
which edition Ussher used.

## Where to look, by kind of work

| Kind of work | Example in chs 1–4 | Cite | Free source to start with |
|---|---|---|---|
| Scripture | "Act. cap. 17. ver. 30." | Book, chapter, verse; note which Latin Bible Ussher's wording follows | Vulgate (Corpus Corporum); Beza and Tremellius–Junius PDFs in `00_source_pdf/` |
| Classical | "Æneid. lib. 8. ver. 723."; Martial; Tacitus | Loeb (or OCT) | A free Latin text, to choose (e.g. Perseus; check terms) |
| Patristic | "Tertul. apol. cap. 5."; "Orig. in Ezechiel. homil. 4."; Eusebius in Rufinus | CCSL / CSEL / SC / GCS; PL or PG otherwise | Corpus Corporum (PL); documentacatholicaomnia.eu |
| Insular, early medieval | Gildas; Bede; *Historia Brittonum*; Prosper | MGH AA 13 and 9; OMT (Colgrave–Mynors for Bede) | dMGH; Plummer 1896 and King 1930 (Bede) |
| Later medieval chronicles | Ralph Baldock (ch3 authority list) | OMT where one exists; otherwise the Rolls Series (working default 2 below) | HathiTrust |
| Early modern printed | Baronius, *Annales*; Camden, *Britannia* 1607; Foxe | The edition Ussher used: place, year, page | Google Books, HathiTrust, Bavarian State Library (MDZ); Lawlor 1900; Boran 2015 |
| Manuscript | "MS. in bibliotheca Cottoniana"; "MS. in bibliotheca Collegii Benedicti Cantabrig." | Today's shelfmark | British Library catalogue; Parker Library on the Web (Corpus Christi College, Cambridge) |
| Not a reference | glosses ("i. e. accusatoribus Christianorum."), variants ("al. Sol.") | Nothing to cite; log the type | — |

## Working defaults (Paul's decisions)

Dr Snoddy's guidance is the standard; we don't put further questions to him. These defaults follow
from it, and Paul can change them:

1. **Oxford Medieval Texts and the MGH** count as "like Loeb or CCSL": for many of Ussher's British
   and Irish sources they are the standard modern edition.
2. **Medieval English chroniclers with no OMT edition:** the Rolls Series serves as the older
   reference work.
3. **Early modern authors** (Baronius, Camden, Foxe): cite the edition Ussher used, with his page,
   and add a modern edition where one exists.
4. **References the 1847 editors changed** (if the 1639 check confirms this happens): give both,
   and mark the row `finding = editor_change`.

## The reference log

**Location:** `04_translation_work/apparatus/`
- `reference_log.csv`: one row per reference, all chapters. Written as UTF-8 with BOM so Excel shows
  Greek and æ correctly, as `latinist_review_sample/review_sheet.csv` already does.
- `README.md`: the columns, the rules for editing by hand, and what the script proposes.

**Working columns** (filled by a person): `ref_id`, `type`, `ussher_citation` (as printed in
Elrington), `ussher_1639`, `work_class` (a row of the table above), `author_work`, `locator`,
`modern_edition`, `migne_ref`, `ussher_edition`, `evidence`, `finding` (`none`, `ocr_error`,
`translation_error`, `ussher_variant`, `editor_change`), `status` (`todo` → `located` →
`verified`, or `dropped`), `checked_by`, `checked_date`, `notes`.

**Helper columns** (kept up to date by the script): `chapter`, `et_vol_page`, `location`,
`segment_id`, `line_ids`, `context`, `prefill` (what the script proposed and why), `source_sha`
and `source_check` (whether the Latin has changed since the row was made).

## Steps

### Step 1. Build the inventory (done 2 December 2026)
Script `08_working_scratch/pipeline_scripts/apparatus_inventory.py`; tests
`08_working_scratch/tests/test_apparatus_inventory.py` (11).
- **Reads** the locked annotation pages of each chapter (ch1 32–45, ch2 46–68, ch3 69–84,
  ch4 85–99) and the reconciled segment files. Never writes to the pages.
- **Rows:** every footnote with text; every body quotation between quote marks (joined across line
  and page breaks as `corpus_phrase_mine._join_lines()` does); verse runs not inside a quotation;
  body lines whose wording suggests a citation.
- **Proposals:** `type` (from the annotator's `kind` in ch1, by pattern in chs 2–4), `work_class`
  (scripture, manuscript), `ussher_edition` where the footnote names one. The four Bible quotations
  in `ch1_scripture_source_inventory.md` are imported as `verified`.
- **Re-running** keeps every row and every working column, refreshes the helper columns, appends new
  references and flags changed or vanished sources. Two runs in a row give a byte-identical file.
- **First build:** 612 rows. Ch1 143 (64 footnotes, 56 quotations, 23 citation candidates),
  ch2 139, ch3 178, ch4 152. No unlocked lines were found.

### Step 2. Pilot by hand on chapter 1
- Work through the ch1 rows: split footnotes that cite several works; classify; find each reference in
  the free sources; fill the columns; set `located` or `verified`.
- Compare every ch1 footnote with the 1639 edition (`ussher_1639`).
- **Time it.** Record minutes per row by type, so the chs 2–4 estimate is measured, not guessed.
- **Report at the end:** counts by status and kind of work, and the references the free sources could
  not settle. That list decides Step 5.

### Step 3. Download the free texts
- First check the terms of use of Corpus Corporum, dMGH, HathiTrust and documentacatholicaomnia,
  and write them into each corpus README before downloading anything.
- Start with what ch1 needs: the Vulgate; the PL volumes of the Fathers cited; dMGH AA 13 (Gildas,
  *Historia Brittonum*) and AA 9 (Prosper); Bede in Plummer (1896) and King (Loeb, 1930).
- One folder each in `09_analysis/external_corpora/<name>/`, with a README giving source URL, date,
  terms and contents. Git-ignore the texts unless their terms allow redistribution.
- Treat downloads as untrusted data: run parsing scripts from outside the folder, with `python -I`.
- The Internet Archive may be blocked on the project VPN; use HathiTrust or Google Books.

### Step 4. A matcher for quotations and unmarked allusions
New script `08_working_scratch/pipeline_scripts/apparatus_match.py`:
- **Normalise both sides** with `lint_translator_notes.norm_latin()` (ſ, æ/œ, ligatures, accents,
  j→i, v→u), `_join_lines()` and `_split_que()`, plus an abbreviation list built during the pilot.
  Strip footnote markers (`^k`).
- **Index** each corpus text as word 5-grams (4-grams for short quotations), keeping its volume and
  column or page.
- **Rank** candidates by shared n-grams, then re-rank with `rapidfuzz`. Write the top 5 per row to
  `04_translation_work/apparatus/match_candidates_chN.jsonl`.
- **Allusions:** run every body sentence against the index; strong candidates become new `allusion`
  rows to check.
- **Nothing is accepted automatically.** A person checks every candidate.
- **Test it on the pilot first:** report how many of the ch1 sources found by hand it recovers
  (with n) before using it on chs 2–4.
- **Tests:** a small fixture corpus in `08_working_scratch/tests/fixtures/`.

### Step 5. Chapters 2–4, and library access
- Repeat Steps 2–4 for chapters 2–4.
- Decide on library access from Step 2's unresolved list. Licensed databases (Library of Latin Texts,
  Loeb) are for checking by hand on their own sites; their licences usually forbid bulk download.

| Option (University of Cincinnati) | Cost, 2 Dec 2026 | Access |
|---|---|---|
| Community user | Free | Databases on library computers only; borrow 5 items for 3 weeks |
| Cincinnati & Hamilton County Public Library card | Free | Borrow from UC with the card and photo ID |
| Donor to UC Libraries | $50+ a year | Community borrower privileges |
| Non-matriculated student, 1 credit hour at UC Clermont | $298 (Ohio) / $600, 2026–27 | Expected home access for the term. **Confirm before paying.** |
| Digital Loeb, personal | $175 first year, then $100 | Loeb only |
| Library of Latin Texts | No personal price published | Ask brepolis@brepols.net |

The Burnam Classics Library holds almost 300,000 print volumes. UC's classics database list includes
the Library of Latin Texts, the Loeb, the Patrologia Latina database and Acta Sanctorum, but not
Oxford Medieval Texts. Check UC's public A–Z database list before registering.

### Step 6. Cross-check the translation of quotations
- For each verified quotation, compare our English with the source's standard English translation.
  Disagreements go to Paul as `finding = translation_error` candidates.
- **Copyright:** don't store the text of in-copyright translations in the repo (the Baker 1930 text
  had to be scrubbed from public history in July 2026). Log edition and page, with at most a short
  quotation. Loeb Bede (King 1930) has been US public domain since 1 January 2026.

## What a finding leads to

- **OCR error in our Latin:** Paul fixes the line in the annotator. That unit's translation, judges,
  note and PDF must then be redone, as in the dropped-line fix of 30 November 2026
  (`04_translation_work/ab/antiquitates_ch1/l0024_fix/README.md`). Batch fixes per chapter.
- **Translation error:** a hand edit, recorded in that chapter's `reconciled/human_edits.md`, then the
  unit's layout and note are redone.
- **Ussher's text differs from the modern edition:** record it (`ussher_variant`) and, where it
  matters, identify the edition or manuscript that has his reading.

## Decided later, not now

How the apparatus is printed. Source notes need their own layer in the notes edition
(`export_latex_facing.py`), not the translator's notes. Decide after the ch1 pilot.

## Checks

- **Step 1:** tests pass; footnote rows per chapter match the footnote counts (64 / 55 / 77 / 38
  with text); a re-run on a filled log leaves it byte-identical.
- **Step 2:** every ch1 row is `located` or `verified`, or its notes say why not.
- **Step 4:** the matcher's recovery of the pilot's known sources is reported with n.

## Next actions

- [x] Build `apparatus_inventory.py` and its tests; generate `reference_log.csv` for chs 1–4
  (2 December 2026, 612 rows).
- [ ] Pilot chapter 1 by hand, timed, with the 1639 comparison. Footnotes traced 2026-12-19 by Claude (45 of 81 references located; see `APPARATUS_CH1_REVIEW.md`); Paul's check, the 30 unfinished references and the body rows remain. Not timed.
- [ ] Check the terms of Corpus Corporum, dMGH, HathiTrust and documentacatholicaomnia.
- [ ] Download the ch1 texts; build and test the matcher on ch1.
- [ ] Find Plummer (1896) and King (1930) scans, Lawlor (1900) and Boran (2015).
- [ ] Check UC's A–Z database list and confirm home access for non-matriculated students, before paying.

## Sources (checked 2 December 2026)

- Corpus Corporum: https://mlat.uzh.ch/browser?path=/ (help: https://mlat.uzh.ch/help.html)
- PL reading copy: https://www.documentacatholicaomnia.eu
- dMGH: https://mgh.de/en/digital-mgh/dmgh
- Loeb Bede (King, 1930): https://openlibrary.org/books/OL7694044M
- H. J. Lawlor, *Primate Ussher's Library before 1641* (1900)
- E. Boran (ed.), *The Correspondence of James Ussher, 1600–1656*, 3 vols (Irish Manuscripts
  Commission, 2015): https://web.marshlibrary.ie/catalogue/Record/36227
- Ussher's library at TCD: https://www.tcd.ie/library/exhibitions/choicebooks/collections.php
- UC Classics Library: https://libraries.uc.edu/libraries/classics.html
- UC community borrowers: https://libraries.uc.edu/borrow-request/borrow-materials.html
- UC affiliate and guest access: https://libraries.uc.edu/search/online-access/affiliates.html
- UC non-matriculated registration: https://www.uc.edu/about/registrar/registration/visiting-students.html
- UC tuition 2026–27: https://www.uc.edu/about/financial-aid/starting/costs.html
- Digital Loeb subscriptions: https://www.loebclassics.com/page/subscribe
- Digital Loeb review (UC Classics Library): https://classicslibrarian.wordpress.com/2014/10/14/resource-review-digital-loeb-classical-library/
- Library of Latin Texts: https://www.libraries.rutgers.edu/databases/latin-databases; Brepolis: https://about.brepolis.net
- OMT in OSEO: https://blogs.bodleian.ox.ac.uk/history/2019/06/19/new-oxford-medieval-texts/
