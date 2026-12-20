# Collaborator setup (working from a clone)

How to get a working copy of this project on another computer, from the
private repo. PDFs and API keys are not in git; you get those separately.

## 1. Clone

```powershell
git clone --branch private-main https://github.com/paulboys/Ussher-private UssherIn
cd UssherIn
git submodule update --init      # ars-review (third-party; only the whitepaper uses it)
```

Push only to this private repo. The public `origin` of the original
working copy must never receive this branch; `.claude/settings.json`
denies `git push origin` for Claude Code sessions.

## 2. Python environment

The working environment is a conda env called `ussher` (Python 3.11).

```powershell
conda create -n ussher python=3.11
conda activate ussher
pip install -r 06_tools_config/python_env_requirements.txt
```

The file is grouped: **core** (annotator, OCR conversion, segmentation,
translation, tests) and **scoring** (COMET/CometKiwi, torch, transformers,
scipy). The scoring group is large; skip it if you will not score.

Scripts that start Python themselves (`scripts/*.ps1`, `scripts/*.bat`)
use `python` from PATH, so run them from the activated env, or set
`USSHERIN_PYTHON` to a python.exe path.

## 3. Keys and settings (not in git)

- Copy `.env.example` to `.env` and fill in the keys you need. The comments
  say which scripts use each one.
- Alternatively, copy `06_tools_config/providers.example.json` to
  `06_tools_config/providers.json`. Both `.env` and `providers.json` are
  gitignored; never commit them.
- Scoring with CometKiwi needs a Hugging Face login with access to the
  gated models: `huggingface-cli login`.
- Claude translation runs call the Claude Code CLI (`claude -p`). Install
  Claude Code, make sure `claude` is on PATH, and log in.

## 4. Source PDFs (not in git)

Copy these into `00_source_pdf/` with exactly these file names. The
annotation pages refer to them by name (page counts in brackets):

- `JamesUssher_Britannicarum ecclesiarum antiquitates_Part1.pdf` (550
  pages annotated; needed for the Antiquitates annotator and pipeline)
- `Disputatio_de_Sacra_Scriptura_contra_R_B_LATIN.pdf` (41) and
  `Disputatio_de_Sacra_Scriptura_contra_R_B_ENGLISH.pdf` (36): Whitaker
- `Annales_Novi_Testamenti_-_Annals_of_the_World_Vol_II.pdf` (6) and
  `The_Annals_of_the_World_1658_English.pdf` (5): Annals tests
- `Britannicarum ecclesiarum antiquitates_ONE_PAGE.pdf` (1)

Optional, reference only (no code uses them): the two 1859 *Notes and
Queries* volumes cited in
[PRIOR_ENGLISH_TRANSLATIONS.md](PRIOR_ENGLISH_TRANSLATIONS.md):
`1859_Antiquitates_EnglishTranslation_notes_queries_medi_27_lond.pdf` (2nd
ser. vol. 7) and
`1859_Antiquitates_EnglishTranslation_notes_queries_s2_08lond_u_of_t.pdf`
(2nd ser. vol. 8).

Without a PDF, its pages still open in the annotator, but the Source PDF
pane is empty and OCR can't run.

## 5. External tools

| Tool | Needed for | Notes |
|---|---|---|
| poppler | `pdf2image` (OCR, layout capture, PDF rendering) | `pdftoppm` must be on PATH |
| Tesseract 5 + `lat`/`grc` data | fallback OCR (`pytesseract`) | Put `lat.traineddata` and `grc.traineddata` in `06_tools_config/tessdata/` (gitignored). They come from the tesseract-ocr tessdata repositories; the copies used here are 9.7 MB and 5.2 MB. See `06_tools_config/tool_installation_guide.md`. |
| MiKTeX (or TeX Live) with `xelatex` | LaTeX facing-page PDFs (`export_latex_facing.py --compile`) | Fonts: Libertinus Serif, plus Junicode (MiKTeX package `junicode`) for the insular letters |
| WSL + Kraken | optional legacy OCR engine | `06_tools_config/wsl_kraken_setup.md`, `python_wsl_requirements.txt` |
| Go 1.22 | Go Claw verifier in `08_working_scratch/phase3b/go-claw` | |
| Internet access | annotator UI | Sortable and pdf.js load from CDNs |

## 6. Check the setup

```powershell
python -m pytest 08_working_scratch/tests -q
python 08_working_scratch/phase3b/scripts/annotation_ui.py
```

Then open http://127.0.0.1:5000. The UI only listens on this computer.

## 7. Working on the same annotations

The annotator saves straight into tracked files:
`08_working_scratch/phase3b/annotations/page_pNNNN.json`, its
`page_pNNNN.edits.jsonl`, and `08_working_scratch/phase3b/diagrams/*`.

- `git pull` before you start a session.
- Commit and push when you finish (`git push private private-main` in the
  original working copy; `git push` in a clone).
- Agree who is working on which pages. If both of you edit the same page
  between syncs, git reports a conflict in that page's JSON and edit log.
  Resolve by keeping one side and re-doing the other edit in the UI.
- Don't hand-edit annotation JSON while the UI has that page open; reload
  the page in the browser after any change made outside the UI.

## Not portable

Scripts in `08_working_scratch/pipeline_scripts/oneoff_notes/` were
one-off historical runs and still contain paths from the original
computer. They are kept for the record, not for re-running.
