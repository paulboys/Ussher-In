<p align="center">
  <img src="Ussher_In_logo_v2.png" alt="Ussher In" width="300"/>
</p>

# Ussher In

**A new English translation of James Ussher's *Britannicarum Ecclesiarum Antiquitates* (1639), working from the 1847 Elrington / Todd Latin edition.**

No complete English translation of the *Antiquitates* has been published, as far as we know. Two partial English versions are known. One is an anonymous seventeenth-century manuscript translation, now Trinity College Dublin MS 1185. It is unpublished and not digitised, and it lacks chapters 1–7, about half of chapter 8, and parts of chapters 16–17 (*Notes and Queries*, 2nd ser., vii (1859), 121–3; TCD catalogue). The other is H. Kendra Baker's 1930 translation of chapter 2, on the Glastonbury traditions. We know of no English version of chapters 1 and 3–7. Sources and details: [07_documentation/PRIOR_ENGLISH_TRANSLATIONS.md](07_documentation/PRIOR_ENGLISH_TRANSLATIONS.md).

This project works from the Latin text as reissued in volumes V–VI of *The Whole Works of the Most Rev. James Ussher, D.D.*, edited by Charles Richard Elrington and (after his death in 1850) James Henthorn Todd, published in Dublin by Hodges & Smith from 1847. The Elrington/Todd edition modernizes some of the 1639 orthography. By the editor's own account (his Advertisement to vol. i, 1847, as quoted in *Notes and Queries*), he verified Ussher's quotations and changed the references to editions in use in 1847. It is not an exact reprint of the 1639 text: an 1859 reviewer found departures from the first edition, some of them readings shared with the 1687 London edition, and noted that it adds no annotation (*Notes and Queries*, 2nd ser., vii (1859), 122–3; viii (1859), 29–31). References to "Ussher's 1639 corpus" elsewhere in this repository should be read as the 1639 work as transmitted by the 1847 Elrington/Todd reissue.

As a foundational history of the early British and Irish churches—their origins, monasticism, and ties to the wider Christian world—this work has remained largely out of reach for English readers. This project aims to change that.

## Background

This project was born from two historical questions I have been asking for years:
1.  How significant was James Ussher's influence on the Westminster Assembly, given the deep parallels between his earlier works and their famous Confession and Catechisms?
2.  How did St. Basil's monastic rule travel from 4th-century Cappadocia to the Celtic monasteries of Ireland and Scotland?

This second line of inquiry led to one primary source with no published English translation: Ussher's *Antiquitates*. This work documents the history of the early insular church, its key figures like Columba, and its connections to the wider Christian world.

As a data scientist unable to read Latin, the only way to answer these questions was to build the tools to make the book accessible. This repository is the result: a data-driven attempt to produce a complete English translation. It combines vision-LLM OCR that a person checks line by line, translations from three language models that review one another's work, deterministic checks that flag problems for a person to decide, and a classicist's rulings on key terms and names.

## How It Works

Each chapter goes through the same steps. Chapters 1, 3 and 4 went through all of them. Chapter 2 differed in three ways: it had four candidate translations, its reconciler also saw Baker's 1930 English where the two align, and it has no recorded flag review.

1. **OCR.** **Google Gemini 3.1 Pro** reads each page image with a prompt written for this edition (see *Paleography-Aware Prompting* below). It keeps ligatures, polytonic Greek and historical numerals as printed, and tags each line by region (header, body, footnote, marginalia, catchword) with the model's confidence. Tesseract and Kraken remain as fallback engines.
2. **Human verification.** In the annotation UI, a person checks each line against the page image, corrects it, and locks it. Only locked lines go on to translation.
3. **Segmentation.** Locked lines are grouped into sentences, following a sentence across a page break. Footnotes are separate units.
4. **Candidate translations.** **Claude Opus 4.8**, **Gemini 3.1 Pro** and **GPT-6.1-Sol** each translate every unit into modern scholarly English, with the same prompt (`ussher_v5`). Chapter 2 also had Claude Fable 5.
5. **Cross-review and reconciliation.** Each candidate is reviewed by the other two model families, using [MQM](https://www.themqm.org/) error categories, and their issues are merged. Claude Opus 4.8 then reconciles each unit: it chooses a base, makes the edits the issues justify, records its reasons and confidence, and marks units that need a person. The model reviewers are lenient, so their scores are used for triage, not as a verdict on quality.
6. **Checks and human review.** Deterministic validators compare the reconciled English with the Latin: structure, numerals, citations, empty or untranslated output, and a controlled glossary of approved and banned renderings. They flag and never rewrite. I rule on each flag (logged in the chapter's `validators/glossary_review.jsonl`), and every change to the English is recorded in the unit's history and in the chapter's `human_edits.md`.
7. **Output.** Footnote markers are placed in the English by a model pass (`place_markers.py`), checked deterministically, and fixed by hand where the pass fails (see *Interlinear Rendering & Footnote Anchoring* below). Each chapter is then typeset as a facing-page Latin–English PDF in `05_final_output/latex/`. A second PDF adds translator's notes, which are drafted by Opus 4.8, checked by Gemini, and redrafted, or written by hand, where the check fails.
8. **Footnote references.** An AI agent leads the search for and retrieval of openly available, digitized sources for each of Ussher's citations. It proposes a bracketed reference for the English footnote and opens a browser showing the digitized records beside Ussher's original citation and body text, for human review and approval. It also compares the 1639 edition (and later editions where useful). Ussher's Latin is left unchanged, and sources consulted, limits and unseen items are logged.

How the prompt was developed and how the output is evaluated: see *Translation Methodology* below.

### Provider configuration

OCR and translation engines are selected via a unified provider config
(see [06_tools_config/providers.README.md](06_tools_config/providers.README.md)).
API keys may be supplied via `06_tools_config/providers.json` or environment
variables of the form `USSHERIN_PROVIDERS_<NAME>_API_KEY`.

### Verification (Go Claw)

A Go module under [08_working_scratch/phase3b/go-claw](08_working_scratch/phase3b/go-claw)
provides deterministic catchword + marginalia verification and a read-only
side-by-side review server (non-port-5000) that complements the Python
Flask annotation UI.

### Paleography-Aware Prompting

The source is the 1847 Elrington/Todd Latin reissue of Ussher's 1639 work, which retains many early-modern features: ligatures (æ/Æ, œ/Œ), polytonic Greek quotations, archaic numeral forms, and a dense scholarly apparatus of footnotes and marginalia. (Long-s is generally regularized in the 1847 setting, but appears in directly reproduced quotations and may surface in OCR of degraded scans.) Rather than relying on a stock OCR model and patching errors after the fact, this pipeline issues an explicit paleography-aware prompt to a vision-capable LLM (Gemini 3.1 Pro) that:

- applies an edition profile: for the 1847 setting it expects a round *s* and emits long-s (ſ) only for an unmistakable glyph, lowering its confidence when unsure,
- preserves ligatures and early-modern abbreviations verbatim,
- preserves polytonic Greek (breathings, accents, iota subscript),
- anchors marginalia to the body line they sit beside,
- emits a separate `catchword` region used by the Go verification layer, and
- suppresses watermarks, show-through, and stamps as non-text noise.

A small annotated gold set (Phase 3b, pages around p0030–p0060) is retained for regression checks and prompt evaluation rather than for model fine-tuning.

### Translation Methodology

No complete or accessible English reference exists for most of the *Antiquitates*, so the prompt could not simply be tuned against one. It was developed in three steps:

1. **On Ussher pages, without a reference.** Prompt versions were A/B-tested on *Antiquitates* pages by an anonymised pairwise LLM judge, against acceptance gates fixed in advance. The refinements removed mechanical defects (footnote markers leaking into the English, empty outputs), but the judge's overall preference never cleared the gates.
2. **On a near-peer with a reference.** William Whitaker's *Disputatio de Sacra Scriptura* (1690 Latin) has a published English translation (Parker Society, 1849), so prompt versions could be scored against it with COMET. The mean rose from 0.7494 to 0.7651 across versions, including one regression that was rolled back.
3. **On Ussher's *Annales Veteris Testamenti*,** which also has an English version. It showed that genre and purpose change what a faithful rendering looks like, so the Ussher prompt asks for modern scholarly English rather than the Parker Society register that the Whitaker tuning rewarded.

The resulting prompt is split into a locked **shared core** (translation rules, lexicon, output contract) and a swappable **corpus skin** (author brief, register clause); only the skin changes per author.

**The held-out test.** Chapter 2 has Baker's 1930 English, which played no part in developing the prompt. Scored on chapter 2, an early prompt version (v2) and the final one (v5) could not be told apart by COMET against Baker, by reference-free CometKiwi, or by an author-fidelity judge, and the pairwise judge's gates (step 1) had not been cleared either. So the refinement removed mechanical defects and set register and citation conventions, but it is not shown to have improved translation quality. On the same benchmark, Opus 4.8 (0.7565), Fable 5 (0.7578) and Gemini 3.1 Pro (0.7576) could not be told apart under COMET either.

**Validate, don't inject.** Adding near-peer example translations to the prompt lowered content fidelity in a one-page test. Adding the glossary rules to the prompt improved terminology compliance, but with no reliable fidelity advantage over checking afterwards. So the glossary stays out of the prompt, as a validator whose log shows which rule fired on which unit.

**Checks in code**, after generation:

- **Omission checks** flag a unit whose English is empty, repeats the Latin, or is much shorter than the source. (The earlier line-by-line runner, `translate_segments.py`, also re-translated an omitted line automatically.)
- **Validators** for structure, numerals, citations, Greek, footnote markers and the controlled glossary. They raise editor flags and never edit the text. The glossary's rulings on terms and names come from a classicist's review of words and phrases mined from the corpus. A translation memory is still planned.

### Interlinear Rendering & Footnote Anchoring

The translated output is rendered as bilingual review documents — a paired
Latin/English **interlinear**, a flowing-prose **reading** view, and a linked
**footnotes** section — by `render_interlinear.py`. Two features keep the dense
scholarly apparatus faithful across page breaks:

- **Cross-page sentence grouping.** A sentence whose Latin runs across a page
  break is translated whole on its home page; the renderer attaches each
  footnote to the page where its anchoring line is actually rendered, so a
  marker and its definition never drift onto different pages.
- **Per-chapter marker-placement pass.** Footnote superscripts (`^a`, `^b`, …)
  are anchored inline in both the Latin and the English. Where the automated
  placement falls back (dumping a marker at a sentence's end), an **agentic
  pass run inside Claude Code** relocates each marker to the English word
  matching its Latin anchor — quotation openings, proper names, or the rendered
  word — then verifies the page deterministically (zero dangling clusters, exact
  marker↔definition parity). The procedure is documented as a repeatable
  per-chapter runbook in
  [07_documentation/MARKER_PLACEMENT_RUNBOOK.md](07_documentation/MARKER_PLACEMENT_RUNBOOK.md).

## Project Status

| Phase | Status |
|---|---|
| Project scaffold & docs | ✅ Complete |
| Pilot OCR validation (pages 30–35) | ✅ Complete |
| Provider config + Gemini OCR adapter | ✅ Complete |
| Phase 3b annotation UI + gold set | ✅ Complete (ongoing review) |
| Go Claw verification module (catchword + marginalia + side-by-side server) | ✅ Complete |
| Paleography prompt evaluation against gold set | ✅ Complete |
| English reference benchmark: Baker 1930 aligned to chapter 2 (60 units) | ✅ Complete |
| Full OCR run (~1200 pages) via Gemini | 🟡 In progress |
| Translation prompt development (Whitaker corpus, COMET + author-fidelity) | ✅ Complete |
| Cross-corpus generalization test (Ussher *Annals*) | ✅ Complete |
| Translation prompt tested on *Antiquitates* pages (p0036, p0039, p0041) | ✅ Complete |
| Held-out prompt test on chapter 2 (Baker): early and final prompts not distinguishable | ✅ Complete |
| Completeness checks (line-level detect-and-rerun; sentence-level omission flags) | ✅ Complete |
| Neuro-symbolic validation — Phase A (controlled glossary) | ✅ Complete |
| Neuro-symbolic validation — Phase C (structural, numeral, citation, Greek and marker validators) | ✅ Complete |
| Neuro-symbolic validation — Phase B (translation memory) | ⬜ Planned |
| Chapters 1–4 (pp. 32–99): multi-model reconciled translation, facing-page and notes PDFs | ✅ Drafts complete; Latinist review pending |
| Interlinear rendering: cross-page sentences + footnote marker anchoring (Chapter 1) | ✅ Complete |
| Chapters 5–17 | ⬜ Pending |

## Quick Start

Setting up from a clone on another computer: see
[07_documentation/COLLABORATOR_SETUP.md](07_documentation/COLLABORATOR_SETUP.md).

1. Place source PDFs in `00_source_pdf/`.
2. Follow setup instructions in `06_tools_config/tool_installation_guide.md`.
3. Copy `06_tools_config/providers.example.json` to `providers.json` and set the Gemini API key, or export `USSHERIN_PROVIDERS_GEMINI_API_KEY`.
4. Review the schema in `07_documentation/SCHEMA.md`.
5. Run pilot OCR using scripts in `08_working_scratch/pipeline_scripts/` (default engine: Gemini 3.1 Pro).
6. Apply quality gates from `07_documentation/QA_WORKFLOW.md` and run the Go Claw verifier (`08_working_scratch/phase3b/go-claw`) before translation.

## Repository Structure

| Directory | Contents |
|---|---|
| `00_source_pdf/` | Canonical source PDFs (git-ignored) |
| `01_raw_ocr_output/` | Raw OCR output by part and page |
| `02_ocr_qc/` | Confidence reports and QA artifacts |
| `03_segmented_text/` | Cleaned and segmented Latin records |
| `04_translation_work/` | Translation drafts and post-edit work |
| `05_final_output/` | Release-ready bilingual documents |
| `06_tools_config/` | Provider configuration, environment setup, legacy Tesseract/Kraken assets |
| `07_documentation/` | Process docs, schema, execution plan |
| `08_working_scratch/` | Pipeline scripts, annotation tooling, Go Claw verification module |

## Collaboration

Contributions are welcome—whether with Latin, historical context, or technical expertise. Please open an issue on GitHub or reach out to paul.d.boys@gmail.com.

## License

Released under the MIT License — see [LICENSE](LICENSE).
