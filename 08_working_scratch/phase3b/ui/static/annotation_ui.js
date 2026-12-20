// Phase 3b annotator — Gemini-OCR redesign.
// Document-shaped editor: page-meta card + header + body|marginalia 2-col grid
// + auto-numbered footnotes + catchword. Body markers (footnote refs) are
// stored as structured records on each body line; superscripts in the rendered
// view are derived from `markers[]`, not free-typed.

let currentPayload = null;
let activeInput = null;
let currentPdfSource = "";
// Edition implied by the OCR-bar PDF dropdown (set by
// applyInferredEditionFromPdf / syncOcrBarToEdition); see currentInferredEdition.
let ocrBarEdition = "";
let ocrBarPart = "";
let isDirty = false;
const DEFAULT_REVIEWER = "Paul Boys";

function markDirty() {
  isDirty = true;
}

function clearDirty() {
  isDirty = false;
}

// ---------------------------------------------------------------------------
// Top bar / status / page selector
// ---------------------------------------------------------------------------
const pageSelect = document.getElementById("pageSelect");
const loadBtn = document.getElementById("loadBtn");
const saveBtn = document.getElementById("saveBtn");
const undoBtn = document.getElementById("undoBtn");
const statusEl = document.getElementById("status");
const pdfFrame = document.getElementById("pdfFrame");
const pdfPaneSourceName = document.getElementById("pdfPaneSourceName");
const pdfPanePageNum = document.getElementById("pdfPanePageNum");

// Page meta fields.
const metaPageNum = document.getElementById("metaPageNum");
const metaPrintedPageNum = document.getElementById("metaPrintedPageNum");
const metaReadingOrderIndex = document.getElementById("metaReadingOrderIndex");
const metaSectionId = document.getElementById("metaSectionId");
const metaSourcePdf = document.getElementById("metaSourcePdf");
const metaReviewer = document.getElementById("metaReviewer");
const metaAnnotationStatus = document.getElementById("metaAnnotationStatus");
const metaReviewStatus = document.getElementById("metaReviewStatus");
const metaNotes = document.getElementById("metaNotes");
const metaOcrPageSummary = document.getElementById("metaOcrPageSummary");
const metaOcrEngine = document.getElementById("metaOcrEngine");
const metaOcrModel = document.getElementById("metaOcrModel");
const metaOcrLang = document.getElementById("metaOcrLang");

// Region containers.
const headerContainer = document.getElementById("headerContainer");
const bodyContainer = document.getElementById("bodyContainer");
const unanchoredMarginaliaContainer = document.getElementById(
  "unanchoredMarginaliaContainer"
);
const footnoteContainer = document.getElementById("footnoteContainer");
const catchwordContainer = document.getElementById("catchwordContainer");
const footnoteSection = document.getElementById("footnoteSection");
const stickyFootnoteSection = document.getElementById("stickyFootnoteSection");
const stickyFootnoteContainer = document.getElementById("stickyFootnoteContainer");
const bodySection = document.getElementById("bodySection");
const metaEditionBadge = document.getElementById("metaEditionBadge");
const metaEditionChangeBtn = document.getElementById("metaEditionChangeBtn");

// Edition chooser modal.
const editionChooserModal = document.getElementById("editionChooserModal");
const editionChooserConfirmBtn = document.getElementById("editionChooserConfirmBtn");
const editionChooserCancelBtn = document.getElementById("editionChooserCancelBtn");

const EDITIONS = {
  "1687_second": {
    label: "1687 Second Edition",
    blurb: "Second-edition typesetting with marginalia rail; long-s, ligatures, Greek/Latin paleography.",
    hasMarginalia: true,
    stickyFootnotes: false,
  },
  "1847_elrington_todd": {
    label: "Elrington & Todd 1847",
    blurb: "Reprint with no marginalia; footnotes typeset at the bottom of the page; 19th-c. Latin/Greek lithography and ligatures.",
    hasMarginalia: false,
    stickyFootnotes: true,
  },
  "whitaker_english": {
    label: "Whitaker, Disputatio (English)",
    blurb: "English translation of Whitaker's Disputatio de Sacra Scriptura; reference text for alignment and benchmarking.",
    hasMarginalia: false,
    stickyFootnotes: true,
    defaultPdf: "Disputatio_de_Sacra_Scriptura_contra_R_B_ENGLISH.pdf",
  },
  "whitaker_latin": {
    label: "Whitaker, Disputatio (Latin)",
    blurb: "Latin original of Whitaker's Disputatio de Sacra Scriptura (1588); 16th-c. scholastic Latin with embedded Patristic Greek.",
    hasMarginalia: false,
    stickyFootnotes: true,
    defaultPdf: "Disputatio_de_Sacra_Scriptura_contra_R_B_LATIN.pdf",
  },
  "annals_latin": {
    label: "Ussher, Annals (Latin)",
    blurb: "Latin original of Ussher's Annales Veteris Testamenti (1650); 17th-c. chronological-historical Latin with Hebrew, Greek, and Patristic citations.",
    hasMarginalia: false,
    stickyFootnotes: true,
    defaultPdf: "Annales_Veteris_Testamenti_-_Annals_of_the_World_Vol_I.pdf",
  },
  "annals_english": {
    label: "Ussher, Annals (English, 1658)",
    blurb: "1658 contemporary English translation of Ussher's Annals; reference for comparison and alignment.",
    hasMarginalia: false,
    stickyFootnotes: true,
    defaultPdf: "The_Annals_of_the_World_1658_English.pdf",
  },
};
const DEFAULT_EDITION = "1687_second";
const PDF_LS_KEY = "ussherInPdf";

function editionConfig(key) {
  return EDITIONS[key] || EDITIONS[DEFAULT_EDITION];
}

function currentEdition() {
  const v = String(currentPayload?.edition || "");
  return EDITIONS[v] ? v : DEFAULT_EDITION;
}

// PDF -> (edition, part) mapping. The PDF dropdown is the single source
// of truth for what document we're working on; edition and part are
// derived from the chosen filename. The explicit map covers the
// blessed corpora; unknown PDFs fall through to filename heuristics
// and finally a sensible default.
const PDF_METADATA = {
  "JamesUssher_Britannicarum ecclesiarum antiquitates_Part1.pdf": {
    edition: "1847_elrington_todd",
    part: "part1",
  },
  "JamesUssher_Britannicarum ecclesiarum antiquitates_Part2.pdf": {
    edition: "1847_elrington_todd",
    part: "part2",
  },
  // One-page test extract used for the early Gemini pilot (annotation p0001).
  "Britannicarum ecclesiarum antiquitates_ONE_PAGE.pdf": {
    edition: "1847_elrington_todd",
    part: "part1",
  },
  "Disputatio_de_Sacra_Scriptura_contra_R_B_ENGLISH.pdf": {
    edition: "whitaker_english",
    part: "whitaker_english",
  },
  "Disputatio_de_Sacra_Scriptura_contra_R_B_LATIN.pdf": {
    edition: "whitaker_latin",
    part: "whitaker_latin",
  },
  "Annales_Veteris_Testamenti_-_Annals_of_the_World_Vol_I.pdf": {
    edition: "annals_latin",
    part: "annals_latin",
  },
  "Annales_Novi_Testamenti_-_Annals_of_the_World_Vol_II.pdf": {
    edition: "annals_latin",
    part: "annals_latin",
  },
  "The_Annals_of_the_World_1658_English.pdf": {
    edition: "annals_english",
    part: "annals_english",
  },
};

function inferPdfMetadata(pdfName) {
  const name = String(pdfName || "");
  if (PDF_METADATA[name]) return PDF_METADATA[name];
  const lower = name.toLowerCase();
  if (lower.includes("disputatio") && lower.includes("english")) {
    return { edition: "whitaker_english", part: "whitaker_english" };
  }
  if (lower.includes("disputatio") && lower.includes("latin")) {
    return { edition: "whitaker_latin", part: "whitaker_latin" };
  }
  if ((lower.includes("annals") || lower.includes("annales")) && lower.includes("english")) {
    return { edition: "annals_english", part: "annals_english" };
  }
  if (lower.includes("annals") || lower.includes("annales")) {
    return { edition: "annals_latin", part: "annals_latin" };
  }
  // Default: assume an Ussher 1847 reissue page; part2 if filename
  // indicates so, else part1.
  const part = /_part2/i.test(name) ? "part2" : "part1";
  return { edition: "1847_elrington_todd", part };
}

// Source of truth for "what edition are we currently working on?"
// Uses ocrBarEdition (set by applyInferredEditionFromPdf, or by
// syncOcrBarToEdition when no PDF matches); falls back to deriving from the
// current PDF dropdown value, then to DEFAULT_EDITION. Uses getElementById
// to be safe to call from helpers that may run before later `const`
// declarations are reached during top-down script execution.
function currentInferredEdition() {
  if (ocrBarEdition) return ocrBarEdition;
  const pdfSelect = document.getElementById("ocrPdfSelect");
  if (pdfSelect && pdfSelect.value) {
    return inferPdfMetadata(pdfSelect.value).edition;
  }
  return DEFAULT_EDITION;
}

// Query string naming the folder a page is stored in. Part 2 has the same
// edition as Part 1 but its own page numbering, so it also sends part=part2.
function corpusQuery(edition, part) {
  const q = [];
  if (edition && edition !== DEFAULT_EDITION) q.push(`edition=${encodeURIComponent(edition)}`);
  if (part === "part2") q.push("part=part2");
  return q.length ? `?${q.join("&")}` : "";
}

function currentInferredPart() {
  if (ocrBarEdition) return ocrBarPart;
  const pdfSelect = document.getElementById("ocrPdfSelect");
  return pdfSelect && pdfSelect.value ? inferPdfMetadata(pdfSelect.value).part : "";
}

const addHeaderBtn = document.getElementById("addHeaderBtn");
const addBodyBtn = document.getElementById("addBodyBtn");
const addFootnoteBtn = document.getElementById("addFootnoteBtn");
const addCatchwordBtn = document.getElementById("addCatchwordBtn");

// Formatting bar.
const superscriptSelectionBtn = document.getElementById("superscriptSelectionBtn");

const FOOTNOTE_KINDS = ["citation", "gloss", "cross_ref", "not_a_note", "other"];
const REVIEW_STATUSES = ["draft", "reviewed", "locked"];

const SUPERSCRIPT_MAP = {
  a: "ᵃ", b: "ᵇ", c: "ᶜ", d: "ᵈ", e: "ᵉ", f: "ᶠ", g: "ᵍ", h: "ʰ", i: "ᶦ",
  j: "ʲ", k: "ᵏ", l: "ˡ", m: "ᵐ", n: "ⁿ", o: "ᵒ", p: "ᵖ", r: "ʳ", s: "ˢ",
  t: "ᵗ", u: "ᵘ", v: "ᵛ", w: "ʷ", x: "ˣ", y: "ʸ", z: "ᶻ",
  A: "ᴬ", B: "ᴮ", D: "ᴰ", E: "ᴱ", G: "ᴳ", H: "ᴴ", I: "ᴵ", J: "ᴶ", K: "ᴷ",
  L: "ᴸ", M: "ᴹ", N: "ᴺ", O: "ᴼ", P: "ᴾ", R: "ᴿ", T: "ᵀ", U: "ᵁ", V: "ⱽ", W: "ᵂ",
  0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹",
  "+": "⁺", "-": "⁻", "=": "⁼", "(": "⁽", ")": "⁾",
};

// ---------------------------------------------------------------------------
// Utilities
// ---------------------------------------------------------------------------
function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function setStatus(message, isError = false) {
  statusEl.textContent = message;
  statusEl.style.color = isError ? "#a30000" : "#224b2b";
}

function updatePdfPaneHeader(sourcePdfKey, pageNum) {
  if (pdfPaneSourceName) {
    const baseName = String(sourcePdfKey || "").split(/[\\/]/).pop() || "";
    pdfPaneSourceName.textContent = baseName || "\u2014";
    pdfPaneSourceName.title = String(sourcePdfKey || "");
  }
  if (pdfPanePageNum) {
    pdfPanePageNum.textContent =
      Number.isFinite(pageNum) && pageNum > 0 ? String(pageNum) : "\u2014";
  }
}

function clone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

// ---------------------------------------------------------------------------
// Undo stack: destructive ops (remove line, delete footnote) push an entry.
// Cleared on page change. Capped at UNDO_LIMIT.
// ---------------------------------------------------------------------------
const undoStack = [];
const UNDO_LIMIT = 30;

function pushUndo(label, undoFn) {
  undoStack.push({ label, undo: undoFn });
  if (undoStack.length > UNDO_LIMIT) undoStack.shift();
  refreshUndoButton();
  markDirty();
}

function clearUndoStack() {
  undoStack.length = 0;
  refreshUndoButton();
}

function performUndo() {
  const entry = undoStack.pop();
  if (!entry) return;
  try {
    entry.undo();
    setStatus(`Undid: ${entry.label}`);
  } catch (err) {
    console.error(err);
    setStatus(`Undo failed: ${err}`, true);
  }
  refreshUndoButton();
}

function refreshUndoButton() {
  if (!undoBtn) return;
  if (undoStack.length === 0) {
    undoBtn.disabled = true;
    undoBtn.title = "Nothing to undo";
    undoBtn.textContent = "Undo";
  } else {
    undoBtn.disabled = false;
    const last = undoStack[undoStack.length - 1];
    undoBtn.title = `Undo: ${last.label} (Ctrl+Z)`;
    undoBtn.textContent = `Undo (${undoStack.length})`;
  }
}

function pad4(n) { return String(n).padStart(4, "0"); }

// ---------------------------------------------------------------------------
// Drag-to-reorder: SortableJS wrapper. Reorders an array in place, pushes
// a single undo entry, and re-renders. Marginalia/footnote anchors travel
// with the line because they reference stable line_id values.
// ---------------------------------------------------------------------------
function attachSortable(container, arrayRef, regionLabel, options = {}) {
  if (!container || typeof Sortable === "undefined") return;
  if (container._sortable) {
    try { container._sortable.destroy(); } catch (e) { /* ignore */ }
    container._sortable = null;
  }
  container._sortable = new Sortable(container, {
    handle: ".drag-handle",
    draggable: options.draggable || ".sort-item",
    animation: 150,
    ghostClass: "sortable-ghost",
    chosenClass: "sortable-chosen",
    onEnd: (evt) => {
      if (evt.oldIndex === evt.newIndex) return;
      if (evt.oldIndex == null || evt.newIndex == null) return;
      if (evt.oldIndex < 0 || evt.oldIndex >= arrayRef.length) return;
      const snapshot = arrayRef.slice();
      const [moved] = arrayRef.splice(evt.oldIndex, 1);
      arrayRef.splice(evt.newIndex, 0, moved);
      if (options.onReorder) options.onReorder();
      applySeq(currentPayload);
      pushUndo(`Reorder ${regionLabel}`, () => {
        arrayRef.length = 0;
        arrayRef.push(...snapshot);
        if (options.onReorder) options.onReorder();
        applySeq(currentPayload);
        renderAll();
      });
      renderAll();
      setStatus(`Reordered ${regionLabel}`);
    },
  });
}

function makeLineId(pageId, region, ordinal) {
  return `${pageId}_${region}_l${pad4(ordinal)}`;
}

function nextFootnoteId(pageId, footnotes) {
  const used = new Set((footnotes || []).map((fn) => String(fn.footnote_id)));
  for (let i = 1; i < 10000; i++) {
    const candidate = `${pageId}_fn_${String(i).padStart(3, "0")}`;
    if (!used.has(candidate)) return candidate;
  }
  return `${pageId}_fn_${Date.now()}`;
}

function bindFocusTracking(container) {
  container.querySelectorAll("input, textarea, select").forEach((el) => {
    el.addEventListener("focus", () => {
      if (el.classList.contains("text-gold") || el.classList.contains("notes-field")) {
        activeInput = el;
      }
    });
  });
}

function toSuperscript(value) {
  let output = "";
  for (const ch of String(value || "")) {
    output += SUPERSCRIPT_MAP[ch] || ch;
  }
  return output;
}

function superscriptSelection() {
  if (!activeInput) return;
  const start = activeInput.selectionStart ?? 0;
  const end = activeInput.selectionEnd ?? 0;
  if (start === end) return; // nothing selected
  const value = activeInput.value;
  const replacement = toSuperscript(value.slice(start, end));
  activeInput.value = value.slice(0, start) + replacement + value.slice(end);
  activeInput.selectionStart = start;
  activeInput.selectionEnd = start + replacement.length;
  activeInput.dispatchEvent(new Event("input", { bubbles: true }));
  activeInput.focus();
}

// ---------------------------------------------------------------------------
// Schema helpers (load / save normalization)
// ---------------------------------------------------------------------------
const REGION_NAMES = ["header", "body", "marginalia", "catchword"];

function normalizePayload(payload) {
  if (!payload || typeof payload !== "object") return;
  payload.regions = payload.regions || {};
  REGION_NAMES.forEach((r) => {
    if (!Array.isArray(payload.regions[r])) payload.regions[r] = [];
  });
  // Ignore legacy regions.footnote (kept on disk for older files but unused).
  if (Array.isArray(payload.regions.footnote)) {
    delete payload.regions.footnote;
  }
  if (!Array.isArray(payload.footnotes)) payload.footnotes = [];

  payload.regions.body.forEach((line) => {
    if (line && typeof line === "object" && !Array.isArray(line.markers)) {
      line.markers = [];
    }
  });

  payload.meta = payload.meta || {};
  payload.meta.reviewer = DEFAULT_REVIEWER;
  // Normalise edition: empty/legacy stays empty so loadPage can prompt.
  if (typeof payload.edition !== "string") payload.edition = "";
  if (payload.edition && !EDITIONS[payload.edition]) payload.edition = "";
}

function applyDefaultReviewer(payload) {
  if (!payload) return;
  payload.meta = payload.meta || {};
  payload.meta.reviewer = DEFAULT_REVIEWER;
  REGION_NAMES.forEach((r) => {
    (payload.regions[r] || []).forEach((line) => {
      if (line && typeof line === "object") line.reviewer = DEFAULT_REVIEWER;
    });
  });
  (payload.footnotes || []).forEach((fn) => {
    if (fn && typeof fn === "object") fn.reviewer = DEFAULT_REVIEWER;
  });
}

// Stamp `seq` on every region array and the footnotes array so it matches
// the current array order (1-based, dense). This is the single source of
// truth for translation / rendering order; `line_id` and `footnote_id`
// stay immutable identifiers.
function applySeq(payload) {
  if (!payload || typeof payload !== "object") return;
  const regions = payload.regions || {};
  REGION_NAMES.forEach((r) => {
    const arr = regions[r];
    if (!Array.isArray(arr)) return;
    arr.forEach((line, idx) => {
      if (line && typeof line === "object") line.seq = idx + 1;
    });
  });
  const fns = payload.footnotes;
  if (Array.isArray(fns)) {
    fns.forEach((fn, idx) => {
      if (fn && typeof fn === "object") fn.seq = idx + 1;
    });
  }
}

function getNextOrdinal(regionName) {
  const lines = currentPayload?.regions?.[regionName] || [];
  let max = 0;
  const pageId = currentPayload?.page_id || pageSelect.value;
  const pattern = new RegExp(`^${pageId}_${regionName}_l(\\d{4})$`);
  lines.forEach((line, idx) => {
    const match = String(line?.line_id || "").match(pattern);
    if (match) max = Math.max(max, Number(match[1]));
    else max = Math.max(max, idx + 1);
  });
  return max + 1;
}

function createEmptyLine(pageId, regionName, ordinal) {
  const line = {
    page_id: pageId,
    region: regionName,
    line_id: makeLineId(pageId, regionName, ordinal),
    text_gold: "",
    text_ocr_original: "",
    marker_id: "",
    review_status: "draft",
    reviewer: DEFAULT_REVIEWER,
    notes: "",
  };
  if (regionName === "body") line.markers = [];
  return line;
}

// ---------------------------------------------------------------------------
// Footnote logic: numbering, body-line rendering, marker insertion
// ---------------------------------------------------------------------------
function bodyLineIndex(pageId, footnote, bodyLines) {
  const target = String(footnote.body_line_id || "");
  const idx = bodyLines.findIndex((line) => String(line.line_id) === target);
  return idx;
}

function renumberFootnotes() {
  if (!currentPayload) return;
  const bodyLines = currentPayload.regions.body || [];
  const fns = currentPayload.footnotes || [];

  // Preserve existing char_offset values keyed by footnote_id so re-numbering
  // doesn't wipe out positional anchors set by the user.
  const oldOffsetByFnId = new Map();
  bodyLines.forEach((line) => {
    (line.markers || []).forEach((m) => {
      if (m && m.footnote_id != null && m.char_offset != null) {
        oldOffsetByFnId.set(String(m.footnote_id), m.char_offset);
      }
    });
  });

  // Sort: anchored (by body line position) first, then orphans in their
  // existing relative order.
  const orphanOrder = new Map();
  fns.forEach((fn, i) => {
    if (!fn.body_line_id) orphanOrder.set(fn.footnote_id, i);
  });
  const sorted = fns.slice().sort((a, b) => {
    const ia = bodyLineIndex(null, a, bodyLines);
    const ib = bodyLineIndex(null, b, bodyLines);
    const aOrphan = ia < 0;
    const bOrphan = ib < 0;
    if (aOrphan && !bOrphan) return 1;
    if (!aOrphan && bOrphan) return -1;
    if (aOrphan && bOrphan) {
      return (orphanOrder.get(a.footnote_id) ?? 0) - (orphanOrder.get(b.footnote_id) ?? 0);
    }
    return ia - ib;
  });

  // Assign sequential marker_number; rebuild markers[] on body lines.
  bodyLines.forEach((line) => { line.markers = []; });
  sorted.forEach((fn, idx) => {
    fn.marker_number = idx + 1;
    if (fn.body_line_id) {
      const bodyLine = bodyLines.find((l) => String(l.line_id) === String(fn.body_line_id));
      if (bodyLine) {
        bodyLine.markers = bodyLine.markers || [];
        const preserved = oldOffsetByFnId.has(String(fn.footnote_id))
          ? oldOffsetByFnId.get(String(fn.footnote_id))
          : null;
        bodyLine.markers.push({
          number: idx + 1,
          footnote_id: fn.footnote_id,
          char_offset: preserved,
        });
      }
    }
  });
  currentPayload.footnotes = sorted;
  applySeq(currentPayload);
}

function renderBodyTextWithMarkers(line) {
  // Returns HTML: text_gold escaped, with <sup> markers spliced inline at
  // each marker.char_offset. Markers without an offset stack at end-of-line.
  const text = line.text_gold || "";
  const all = (line.markers || []).slice();
  const positioned = all
    .filter((m) => m && m.char_offset != null)
    .sort((a, b) => a.char_offset - b.char_offset);
  const trailing = all.filter((m) => !m || m.char_offset == null);
  const fnByNumber = (n) => (currentPayload?.footnotes || []).find((fn) => fn.marker_number === n);
  const renderBadge = (m) => {
    const fn = fnByNumber(m.number);
    const tip = fn ? escapeHtml((fn.text_gold || "").slice(0, 60)) : `footnote ${m.number}`;
    // Prefer the printed marker_id glyph (e.g. 'y') over the sequential
    // marker_number so the preview matches the source page typography.
    const label = fn && fn.marker_id ? fn.marker_id : m.number;
    return `<sup class="marker-badge" data-fn-id="${escapeHtml(m.footnote_id)}" title="${tip}">${escapeHtml(String(label))}</sup>`;
  };
  let html = "";
  let cursor = 0;
  for (const m of positioned) {
    const offset = Math.max(cursor, Math.min(text.length, m.char_offset));
    html += escapeHtml(text.slice(cursor, offset));
    html += renderBadge(m);
    cursor = offset;
  }
  html += escapeHtml(text.slice(cursor));
  if (trailing.length > 0) {
    html += " " + trailing.map(renderBadge).join(" ");
  }
  return html || "&nbsp;";
}

// ---------------------------------------------------------------------------
// Card builders
// ---------------------------------------------------------------------------
function buildLineCardSimple(line, regionName, options = {}) {
  const card = document.createElement("div");
  card.className = `line-card line-card-${regionName}`;
  card.dataset.lineId = line.line_id || "";

  const safeId = escapeHtml(line.line_id || regionName);
  const safeText = escapeHtml(line.text_gold || "");
  const safeNotes = escapeHtml(line.notes || "");
  const reviewOpts = REVIEW_STATUSES.map(
    (s) => `<option value="${s}" ${line.review_status === s ? "selected" : ""}>${s}</option>`
  ).join("");

  card.innerHTML = `
    <div class="line-head">
      <button type="button" class="drag-handle" tabindex="-1" title="Drag to reorder" aria-label="Drag to reorder">⋮⋮</button>
      <span class="line-pos" title="Reading-order position">${options.position ?? ""}</span>
      <span class="line-id" title="Stable identifier (does not change on reorder)">${safeId}</span>
      <div class="line-head-right">
        <select class="review-status-chip" data-field="review_status">${reviewOpts}</select>
        ${options.showRemove ? '<button type="button" class="line-remove-btn">Remove</button>' : ""}
      </div>
    </div>
    <textarea class="text-gold" data-field="text_gold" rows="1">${safeText}</textarea>
    <input class="notes-field" type="text" data-field="notes" placeholder="notes" value="${safeNotes}">
  `;

  bindLineFieldEvents(card, line);
  bindFocusTracking(card);

  if (options.showRemove) {
    card.querySelector(".line-remove-btn").addEventListener("click", () => options.onRemove?.());
  }
  return card;
}

function buildBodyLineCard(line, idx, options = {}) {
  const card = document.createElement("div");
  card.className = "line-card line-card-body";
  card.dataset.lineId = line.line_id || "";

  const safeId = escapeHtml(line.line_id || `body_${idx + 1}`);
  const safeText = escapeHtml(line.text_gold || "");
  const safeNotes = escapeHtml(line.notes || "");
  const reviewOpts = REVIEW_STATUSES.map(
    (s) => `<option value="${s}" ${line.review_status === s ? "selected" : ""}>${s}</option>`
  ).join("");

  card.innerHTML = `
    <div class="line-head">
      <button type="button" class="drag-handle" tabindex="-1" title="Drag to reorder" aria-label="Drag to reorder">⋮⋮</button>
      <span class="line-pos" title="Reading-order position">${idx + 1}</span>
      <span class="line-id" title="Stable identifier (does not change on reorder)">${safeId}</span>
      <div class="line-head-right">
        <button type="button" class="add-marker-btn" title="Insert footnote marker at the cursor position in this line (or end of line)">+ Footnote here</button>
        <button type="button" class="make-sup-btn" title="Select exactly one character in the text below, then click here to convert it into a superscript footnote marker">⁺ Make superscript</button>
        <select class="review-status-chip" data-field="review_status">${reviewOpts}</select>
        ${options.showRemove ? '<button type="button" class="line-remove-btn">Remove</button>' : ""}
      </div>
    </div>
    <textarea class="text-gold body-text-gold" data-field="text_gold" data-line-id="${escapeHtml(line.line_id || "")}" rows="1">${safeText}</textarea>
    <div class="body-markers-preview"></div>
    <input class="notes-field" type="text" data-field="notes" placeholder="notes" value="${safeNotes}">
  `;

  bindLineFieldEvents(card, line);
  bindFocusTracking(card);
  card.appendChild(buildLayoutControls(line, card));

  const ta = card.querySelector(".body-text-gold");
  const preview = card.querySelector(".body-markers-preview");
  const renderMarkers = () => {
    preview.innerHTML = renderBodyTextWithMarkers(line);
  };
  renderMarkers();
  // Re-render preview live as the user types.
  ta.addEventListener("input", renderMarkers);

  const addBtn = card.querySelector(".add-marker-btn");
  // Don't steal focus on mousedown so the textarea selection survives.
  addBtn.addEventListener("mousedown", (e) => e.preventDefault());
  addBtn.addEventListener("click", () => {
    const offset = (document.activeElement === ta || activeInput === ta)
      ? (ta.selectionStart ?? null)
      : null;
    addFootnoteAnchored(line.line_id, offset);
  });

  const supBtn = card.querySelector(".make-sup-btn");
  supBtn.addEventListener("mousedown", (e) => e.preventDefault());
  supBtn.addEventListener("click", () => {
    const target = (document.activeElement === ta || activeInput === ta) ? ta : null;
    markSelectionAsSuperscript(line, target);
  });

  // Shift+click on a rendered <sup> badge in the preview unmarks it,
  // restoring the original character to text_gold at its char_offset.
  preview.addEventListener("click", (event) => {
    const sup = event.target.closest("sup.marker-badge");
    if (!sup) return;
    if (!event.shiftKey) return;
    event.preventDefault();
    const fnId = sup.getAttribute("data-fn-id") || "";
    unmarkSuperscript(line, fnId);
  });

  if (options.showRemove) {
    card.querySelector(".line-remove-btn").addEventListener("click", () => options.onRemove?.());
  }

  return card;
}

// ---------------------------------------------------------------------------
// Print layout per body line (proposed by capture_layout.py, confirmed here).
// line.layout = {block, para_start, centered, indent_left, indent_right,
// smaller_type}; line.layout_status = "proposed" | "confirmed". Editing any
// control confirms that line; "Confirm page layout" confirms the rest.
// ---------------------------------------------------------------------------
const LAYOUT_BLOCKS = ["prose", "verse", "block_quote", "heading", "argument"];
const LAYOUT_INDENTS = ["none", "small", "large"];
const LAYOUT_DEFAULT = {
  block: "prose", para_start: false, centered: false,
  indent_left: "none", indent_right: "none", smaller_type: false,
};

function applyLayoutClasses(card, line) {
  const lay = line.layout || LAYOUT_DEFAULT;
  LAYOUT_BLOCKS.forEach((b) => card.classList.toggle(`layout-${b}`, lay.block === b));
  card.classList.toggle("layout-para", !!lay.para_start);
  const chip = card.querySelector(".layout-status");
  if (chip) {
    const st = line.layout ? (line.layout_status || "proposed") : "none";
    chip.textContent = st === "none" ? "no layout" : st;
    chip.className = `layout-status layout-status-${st}`;
  }
}

function buildLayoutControls(line, card) {
  const row = document.createElement("div");
  row.className = "layout-row";
  const lay = line.layout || LAYOUT_DEFAULT;
  const sel = (field, values) =>
    `<select data-layout="${field}">${values.map(
      (v) => `<option value="${v}" ${lay[field] === v ? "selected" : ""}>${v.replace("_", " ")}</option>`
    ).join("")}</select>`;
  const chk = (field, label, title) =>
    `<label title="${title}"><input type="checkbox" data-layout="${field}" ${lay[field] ? "checked" : ""}>${label}</label>`;
  row.innerHTML = `
    <span class="layout-label">Layout</span>
    ${sel("block", LAYOUT_BLOCKS)}
    ${chk("para_start", "¶", "New paragraph starts on this line (first-line indent)")}
    ${chk("centered", "centre", "Centred on the measure")}
    ${chk("smaller_type", "small type", "Printed in smaller type")}
    <span class="layout-label" title="Indent from left / right margin (whole block)">indent L</span>${sel("indent_left", LAYOUT_INDENTS)}
    <span class="layout-label">R</span>${sel("indent_right", LAYOUT_INDENTS)}
    <span class="layout-status"></span>
  `;
  row.querySelectorAll("[data-layout]").forEach((el) => {
    el.addEventListener("change", () => {
      const next = { ...LAYOUT_DEFAULT, ...(line.layout || {}) };
      const f = el.dataset.layout;
      next[f] = el.type === "checkbox" ? el.checked : el.value;
      line.layout = next;
      line.layout_status = "confirmed";
      applyLayoutClasses(card, line);
      markDirty();
    });
  });
  applyLayoutClasses(card, line);
  return row;
}

function confirmPageLayout() {
  const body = currentPayload?.regions?.body || [];
  let n = 0;
  body.forEach((line) => {
    if (!line.layout) { line.layout = { ...LAYOUT_DEFAULT }; }
    if (line.layout_status !== "confirmed") { line.layout_status = "confirmed"; n++; }
  });
  if (n) { markDirty(); renderAll(); }
  setStatus(n ? `Layout confirmed for ${n} line(s) (unsaved)` : "Layout already confirmed for every body line");
}

function bindLineFieldEvents(card, line) {
  card.querySelectorAll("[data-field]").forEach((el) => {
    const handler = () => {
      const field = el.dataset.field;
      line[field] = el.type === "checkbox" ? el.checked : el.value;
      markDirty();
    };
    el.addEventListener("input", handler);
    el.addEventListener("change", handler);
  });
}

// ---------------------------------------------------------------------------
// Marginalia block (Option C: stacked fragments visually grouped)
// ---------------------------------------------------------------------------
function buildMarginaliaBlock(marginaliaList) {
  const block = document.createElement("div");
  block.className = "marginalia-block";
  marginaliaList.forEach((line) => {
    block.appendChild(buildMarginaliaCard(line));
  });
  return block;
}

function buildMarginaliaCard(line) {
  const card = document.createElement("div");
  card.className = "line-card line-card-marginalia";
  card.dataset.lineId = line.line_id || "";

  const safeId = escapeHtml(line.line_id || "marg");
  const safeText = escapeHtml(line.text_gold || "");
  const safeNotes = escapeHtml(line.notes || "");
  const safeMarker = escapeHtml(line.marker_id || "");

  // Anchor dropdown: list all body line_ids on the page + an "(unanchored)" option.
  const bodyLines = currentPayload?.regions?.body || [];
  const currentTarget = resolveMarginaliaAnchor(line);
  const anchorOpts = ['<option value="">(unanchored)</option>']
    .concat(
      bodyLines.map(
        (b) =>
          `<option value="${escapeHtml(b.line_id)}" ${b.line_id === currentTarget ? "selected" : ""}>${escapeHtml(b.line_id)}</option>`
      )
    )
    .join("");

  card.innerHTML = `
    <div class="line-head">
      <span class="line-id">${safeId}</span>
      <div class="line-head-right">
        <input class="marker-id-mini" type="text" data-field="marker_id" placeholder="m" value="${safeMarker}">
        <button type="button" class="line-remove-btn marginalia-remove-btn" title="Remove this marginalia line">Remove</button>
      </div>
    </div>
    <textarea class="text-gold" data-field="text_gold" rows="1">${safeText}</textarea>
    ${mergeRowHtml}
    <div class="line-row">
      <label class="anchor-row">Anchor
        <select class="anchor-select">${anchorOpts}</select>
      </label>
      <button type="button" class="anchor-at-cursor-btn" title="Click in a body line at the desired position, then click here to anchor this marginalia to that position">📍 At body cursor</button>
      <input class="notes-field" type="text" data-field="notes" placeholder="notes" value="${safeNotes}">
    </div>
  `;

  bindLineFieldEvents(card, line);
  bindFocusTracking(card);

  card.querySelector(".anchor-select").addEventListener("change", (event) => {
    const newTarget = event.target.value || null;
    setMarginaliaAnchor(line, newTarget);
    renderAll();
  });
  const atCursorBtn = card.querySelector(".anchor-at-cursor-btn");
  atCursorBtn.addEventListener("mousedown", (e) => e.preventDefault());
  atCursorBtn.addEventListener("click", () => {
    if (!activeInput || !activeInput.classList.contains("body-text-gold")) {
      setStatus("Click inside a body line first, then 📍 At body cursor.", true);
      return;
    }
    const bodyLineId = activeInput.dataset.lineId || "";
    const offset = activeInput.selectionStart ?? null;
    setMarginaliaAnchor(line, bodyLineId, offset);
    renderAll();
  });
  const removeBtn = card.querySelector(".marginalia-remove-btn");
  if (removeBtn) {
    removeBtn.addEventListener("click", () => removeMarginaliaLine(line));
  }
  return card;
}

function removeMarginaliaLine(line) {
  if (!currentPayload) return;
  const marg = currentPayload.regions?.marginalia;
  if (!Array.isArray(marg)) return;
  const idx = marg.findIndex((l) => l.line_id === line.line_id);
  if (idx < 0) return;

  // Snapshot the line and any footnote(s) referencing it so undo can restore both.
  const lineSnapshot = clone(marg[idx]);
  const fns = currentPayload.footnotes || [];
  const fnSnapshots = fns
    .map((fn, i) => ({ index: i, fn: clone(fn) }))
    .filter(({ fn }) =>
      Array.isArray(fn.source_marginalia_line_ids) &&
      fn.source_marginalia_line_ids.includes(line.line_id)
    );

  // Remove the marginalia line.
  marg.splice(idx, 1);

  // Detach from any footnote and drop now-empty marginalia-derived footnotes.
  fns.forEach((fn) => {
    if (Array.isArray(fn.source_marginalia_line_ids)) {
      fn.source_marginalia_line_ids = fn.source_marginalia_line_ids.filter(
        (id) => id !== line.line_id
      );
    }
  });
  for (let i = fns.length - 1; i >= 0; i--) {
    const fn = fns[i];
    if (
      fn.source_region === "marginalia" &&
      (!fn.source_marginalia_line_ids || fn.source_marginalia_line_ids.length === 0) &&
      !fn.text_gold
    ) {
      fns.splice(i, 1);
    }
  }
  renumberFootnotes();

  pushUndo(`Remove marginalia ${lineSnapshot.line_id || idx + 1}`, () => {
    const margList = currentPayload.regions.marginalia || (currentPayload.regions.marginalia = []);
    margList.splice(Math.min(idx, margList.length), 0, lineSnapshot);
    const fnList = currentPayload.footnotes || (currentPayload.footnotes = []);
    fnSnapshots
      .slice()
      .sort((a, b) => a.index - b.index)
      .forEach(({ index, fn }) => {
        const existing = fnList.findIndex((f) => f.footnote_id === fn.footnote_id);
        if (existing >= 0) {
          fnList[existing] = fn;
        } else {
          fnList.splice(Math.min(index, fnList.length), 0, fn);
        }
      });
    renumberFootnotes();
    renderAll();
  });
  renderAll();
}

function resolveMarginaliaAnchor(marginaliaLine) {
  // Look for a footnote whose source_marginalia_line_ids contains this line.
  const fns = currentPayload?.footnotes || [];
  const fn = fns.find((f) =>
    Array.isArray(f.source_marginalia_line_ids) &&
    f.source_marginalia_line_ids.includes(marginaliaLine.line_id)
  );
  return fn ? fn.body_line_id || "" : "";
}

function setMarginaliaAnchor(marginaliaLine, newBodyLineId, charOffset = null) {
  // Move this marginalia line out of any existing footnote and into either an
  // existing footnote anchored to newBodyLineId (if exactly one) or a new one.
  // Then renumber. Keeps things simple — full split/merge UI is a follow-up.
  const fns = currentPayload.footnotes || (currentPayload.footnotes = []);
  // Remove from current footnote.
  fns.forEach((fn) => {
    if (Array.isArray(fn.source_marginalia_line_ids)) {
      fn.source_marginalia_line_ids = fn.source_marginalia_line_ids.filter(
        (id) => id !== marginaliaLine.line_id
      );
    }
  });
  // Drop empty footnotes.
  for (let i = fns.length - 1; i >= 0; i--) {
    const fn = fns[i];
    if (
      (!fn.source_marginalia_line_ids || fn.source_marginalia_line_ids.length === 0) &&
      fn.source_region === "marginalia" &&
      !fn.text_gold
    ) {
      fns.splice(i, 1);
    }
  }
  let targetFnId = null;
  if (newBodyLineId) {
    // Find an existing footnote on this body line, or create a new one.
    let target = fns.find((fn) => fn.body_line_id === newBodyLineId);
    if (!target) {
      target = {
        footnote_id: nextFootnoteId(currentPayload.page_id, fns),
        page_id: currentPayload.page_id,
        marker_number: 0,
        body_line_id: newBodyLineId,
        text_gold: marginaliaLine.text_gold || "",
        text_ocr_original: marginaliaLine.text_ocr_original || marginaliaLine.text_gold || "",
        kind: "citation",
        source_region: "marginalia",
        source_marginalia_line_ids: [],
        review_status: "draft",
        notes: "",
      };
      fns.push(target);
    }
    if (!target.source_marginalia_line_ids.includes(marginaliaLine.line_id)) {
      target.source_marginalia_line_ids.push(marginaliaLine.line_id);
    }
    targetFnId = target.footnote_id;
  }
  renumberFootnotes();
  if (charOffset != null && newBodyLineId && targetFnId) {
    const bodyLine = (currentPayload.regions.body || []).find(
      (l) => String(l.line_id) === String(newBodyLineId)
    );
    const marker = (bodyLine?.markers || []).find(
      (m) => String(m.footnote_id) === String(targetFnId)
    );
    if (marker) marker.char_offset = charOffset;
  }
}

// ---------------------------------------------------------------------------
// Footnote cards
// ---------------------------------------------------------------------------
// Footnote an unanchored (continuation) card most likely continues: walk back
// from its first source marginalia line, in printed order, to the nearest line
// that carries a marker, and pick the footnote built from that line.
function likelyMergeTarget(fn) {
  const fns = currentPayload?.footnotes || [];
  const marg = (currentPayload?.regions?.marginalia || [])
    .slice()
    .sort((a, b) => (a.seq || 0) - (b.seq || 0));
  const src = (fn.source_marginalia_line_ids || [])[0];
  let i = marg.findIndex((l) => l.line_id === src);
  for (i = i - 1; i >= 0; i--) {
    if (String(marg[i].marker_id || "").trim()) {
      const hit = fns.find(
        (f) => f !== fn && (f.source_marginalia_line_ids || []).includes(marg[i].line_id)
      );
      if (hit) return hit;
    }
  }
  const idx = fns.indexOf(fn);
  for (let j = idx - 1; j >= 0; j--) if (fns[j].marker_id) return fns[j];
  return null;
}

function buildFootnoteCard(fn) {
  const card = document.createElement("div");
  card.className = "footnote-card";
  card.dataset.footnoteId = fn.footnote_id || "";

  const safeId = escapeHtml(fn.footnote_id || "");
  const safeText = escapeHtml(fn.text_gold || "");
  const safeNotes = escapeHtml(fn.notes || "");
  const safeAnchor = escapeHtml(fn.body_line_id || "(unanchored)");
  const kindOpts = FOOTNOTE_KINDS.map(
    (k) => `<option value="${k}" ${fn.kind === k ? "selected" : ""}>${k}</option>`
  ).join("");
  const reviewOpts = REVIEW_STATUSES.map(
    (s) => `<option value="${s}" ${fn.review_status === s ? "selected" : ""}>${s}</option>`
  ).join("");

  const bodyLines = currentPayload?.regions?.body || [];
  const anchorOpts = ['<option value="">(unanchored)</option>']
    .concat(
      bodyLines.map(
        (b) =>
          `<option value="${escapeHtml(b.line_id)}" ${b.line_id === fn.body_line_id ? "selected" : ""}>${escapeHtml(b.line_id)}</option>`
      )
    )
    .join("");

  const isContinuationCandidate = !fn.body_line_id && !String(fn.marker_id || "").trim();
  const mergeDefault = isContinuationCandidate ? likelyMergeTarget(fn) : null;
  const mergeOpts = (currentPayload?.footnotes || [])
    .filter((f) => f !== fn)
    .map((f) => {
      const label = `${f.marker_id || f.marker_number || "?"} — ${escapeHtml((f.text_gold || "").slice(0, 40))}`;
      return `<option value="${escapeHtml(f.footnote_id)}" ${mergeDefault && f.footnote_id === mergeDefault.footnote_id ? "selected" : ""}>${label}</option>`;
    })
    .join("");
  const mergeRowHtml = isContinuationCandidate
    ? `<div class="line-row merge-row">
         <label class="anchor-row">Continues
           <select class="merge-target">${mergeOpts}</select>
         </label>
         <button type="button" class="footnote-merge-btn" title="Append this text (new line) to the chosen footnote and delete this card">Merge into</button>
       </div>`
    : "";

  card.innerHTML = `
    <div class="footnote-head">
      <button type="button" class="drag-handle" tabindex="-1" title="Drag to reorder" aria-label="Drag to reorder">⋮⋮</button>
      <sup class="footnote-marker-badge">${escapeHtml(String(fn.marker_id || fn.marker_number || "?"))}</sup>
      <span class="footnote-id">${safeId}</span>
      <span class="footnote-anchor">→ ${safeAnchor}</span>
      <select class="footnote-kind" data-field="kind">${kindOpts}</select>
      <select class="review-status-chip" data-field="review_status">${reviewOpts}</select>
      <button type="button" class="footnote-remove-btn">Delete</button>
    </div>
    <textarea class="text-gold" data-field="text_gold" rows="1">${safeText}</textarea>
    <div class="line-row">
      <label class="anchor-row">Anchor
        <select class="anchor-select">${anchorOpts}</select>
      </label>
      <button type="button" class="anchor-at-cursor-btn" title="Click in a body line at the desired position, then click here to position this footnote's marker there">📍 At body cursor</button>
      <input class="notes-field" type="text" data-field="notes" placeholder="notes" value="${safeNotes}">
    </div>
  `;

  card.querySelectorAll("[data-field]").forEach((el) => {
    const handler = () => {
      const field = el.dataset.field;
      fn[field] = el.type === "checkbox" ? el.checked : el.value;
    };
    el.addEventListener("input", handler);
    el.addEventListener("change", handler);
  });
  bindFocusTracking(card);

  card.querySelector(".anchor-select").addEventListener("change", (event) => {
    fn.body_line_id = event.target.value || "";
    renumberFootnotes();
    renderAll();
  });

  const fnAtCursorBtn = card.querySelector(".anchor-at-cursor-btn");
  fnAtCursorBtn.addEventListener("mousedown", (e) => e.preventDefault());
  fnAtCursorBtn.addEventListener("click", () => {
    if (!activeInput || !activeInput.classList.contains("body-text-gold")) {
      setStatus("Click inside a body line first, then 📍 At body cursor.", true);
      return;
    }
    const bodyLineId = activeInput.dataset.lineId || "";
    const offset = activeInput.selectionStart ?? null;
    fn.body_line_id = bodyLineId;
    renumberFootnotes();
    if (bodyLineId && offset != null) {
      const bodyLine = (currentPayload.regions.body || []).find(
        (l) => String(l.line_id) === String(bodyLineId)
      );
      const marker = (bodyLine?.markers || []).find(
        (m) => String(m.footnote_id) === String(fn.footnote_id)
      );
      if (marker) marker.char_offset = offset;
    }
    renderAll();
  });

  const mergeBtn = card.querySelector(".footnote-merge-btn");
  if (mergeBtn) {
    mergeBtn.addEventListener("click", () => {
      const fns = currentPayload.footnotes || [];
      const targetId = card.querySelector(".merge-target")?.value;
      const target = fns.find((f) => f.footnote_id === targetId);
      const idx = fns.indexOf(fn);
      if (!target || idx < 0) {
        setStatus("Pick the footnote this text continues.", true);
        return;
      }
      const targetBefore = clone(target);
      const snapshot = clone(fn);
      const join = (a, b) => (a ? `${a}
${b}` : b);
      target.text_gold = join(target.text_gold || "", fn.text_gold || "");
      target.text_ocr_original = join(target.text_ocr_original || "", fn.text_ocr_original || "");
      target.source_marginalia_line_ids = (target.source_marginalia_line_ids || []).concat(
        (fn.source_marginalia_line_ids || []).filter(
          (id) => !(target.source_marginalia_line_ids || []).includes(id)
        )
      );
      fns.splice(idx, 1);
      renumberFootnotes();
      pushUndo(`Merge footnote ${snapshot.footnote_id} into ${target.footnote_id}`, () => {
        const list = currentPayload.footnotes || (currentPayload.footnotes = []);
        const t = list.find((f) => f.footnote_id === targetBefore.footnote_id);
        if (t) Object.assign(t, targetBefore);
        list.splice(Math.min(idx, list.length), 0, snapshot);
        renumberFootnotes();
        renderAll();
      });
      markDirty();
      renderAll();
    });
  }

  card.querySelector(".footnote-remove-btn").addEventListener("click", () => {
    const fns = currentPayload.footnotes || [];
    const idx = fns.indexOf(fn);
    if (idx < 0) return;
    const snapshot = clone(fn);
    const labelNum = snapshot.marker_number || snapshot.footnote_id;
    fns.splice(idx, 1);
    renumberFootnotes();
    pushUndo(`Delete footnote ${labelNum}`, () => {
      const list = currentPayload.footnotes || (currentPayload.footnotes = []);
      list.splice(Math.min(idx, list.length), 0, snapshot);
      renumberFootnotes();
      renderAll();
    });
    renderAll();
  });

  return card;
}

function addFootnoteAnchored(bodyLineId, charOffset = null) {
  if (!currentPayload) return;
  const fns = currentPayload.footnotes || (currentPayload.footnotes = []);
  const newId = nextFootnoteId(currentPayload.page_id, fns);
  fns.push({
    footnote_id: newId,
    page_id: currentPayload.page_id,
    marker_number: 0,
    body_line_id: bodyLineId || "",
    text_gold: "",
    text_ocr_original: "",
    kind: "citation",
    source_region: "manual",
    source_marginalia_line_ids: [],
    review_status: "draft",
    notes: "",
  });
  renumberFootnotes();
  if (charOffset != null && bodyLineId) {
    const bodyLine = (currentPayload.regions.body || []).find(
      (l) => String(l.line_id) === String(bodyLineId)
    );
    const marker = (bodyLine?.markers || []).find((m) => String(m.footnote_id) === String(newId));
    if (marker) marker.char_offset = charOffset;
  }
  markDirty();
  renderAll();
}

// Convert a single selected character in a body textarea into a superscript
// footnote marker. The character is removed from text_gold; if an orphan
// footnote with marker_id == symbol exists, it is linked; otherwise a new
// footnote is created with that marker_id so the user can fill in the text.
function markSelectionAsSuperscript(line, ta) {
  if (!currentPayload || !line) return;
  if (!ta) {
    setStatus("Click into the body line text first, then select a single character.", true);
    return;
  }
  const start = ta.selectionStart ?? 0;
  const end = ta.selectionEnd ?? 0;
  if (end - start !== 1) {
    setStatus("Select exactly one character to mark as superscript.", true);
    return;
  }
  const text = String(line.text_gold || "");
  const symbol = text.slice(start, end);
  if (!/^[A-Za-z0-9*†‡§]$/.test(symbol)) {
    setStatus(`Cannot use '${symbol}' as a marker symbol.`, true);
    return;
  }

  const beforeText = text;
  const beforeMarkers = clone(line.markers || []);
  const beforeFootnotes = clone(currentPayload.footnotes || []);

  // Strip the chosen char from the text.
  const cleanText = text.slice(0, start) + text.slice(end);
  line.text_gold = cleanText;

  // Try to claim an existing orphan footnote whose marker_id matches.
  const fns = currentPayload.footnotes || (currentPayload.footnotes = []);
  let target = fns.find(
    (fn) =>
      String(fn.marker_id || "") === symbol &&
      (!fn.body_line_id || fn.body_line_id === line.line_id)
  );
  let createdNew = false;
  if (!target) {
    const newId = nextFootnoteId(currentPayload.page_id, fns);
    target = {
      footnote_id: newId,
      page_id: currentPayload.page_id,
      marker_number: 0,
      marker_id: symbol,
      body_line_id: line.line_id,
      text_gold: "",
      text_ocr_original: "",
      kind: "citation",
      source_region: "manual",
      source_marginalia_line_ids: [],
      review_status: "draft",
      notes: "",
    };
    fns.push(target);
    createdNew = true;
  } else {
    target.body_line_id = line.line_id;
  }

  renumberFootnotes();
  // Set the char_offset on the marker that renumberFootnotes just rebuilt.
  const marker = (line.markers || []).find(
    (m) => String(m.footnote_id) === String(target.footnote_id)
  );
  if (marker) marker.char_offset = start;

  pushUndo(`Mark '${symbol}' superscript on ${line.line_id}`, () => {
    line.text_gold = beforeText;
    line.markers = beforeMarkers;
    currentPayload.footnotes = beforeFootnotes;
    renumberFootnotes();
    renderAll();
  });

  setStatus(
    createdNew
      ? `Created footnote with marker '${symbol}' — fill in its text.`
      : `Linked superscript '${symbol}' to existing footnote.`
  );
  renderAll();
}

// Inverse of markSelectionAsSuperscript: drop the marker and re-insert
// its symbol character into text_gold at the marker's char_offset. Used
// by Shift+click on a rendered <sup> badge.
function unmarkSuperscript(line, footnoteId) {
  if (!currentPayload || !line || !footnoteId) return;
  const markers = line.markers || [];
  const idx = markers.findIndex((m) => String(m.footnote_id) === String(footnoteId));
  if (idx < 0) return;
  const marker = markers[idx];
  const fn = (currentPayload.footnotes || []).find(
    (f) => String(f.footnote_id) === String(footnoteId)
  );
  const symbol = String(fn?.marker_id || "").slice(0, 1);
  if (!symbol) {
    setStatus("This marker has no symbol recorded; cannot reinsert. Remove it via the footnote list instead.", true);
    return;
  }
  const offset =
    typeof marker.char_offset === "number"
      ? Math.max(0, Math.min((line.text_gold || "").length, marker.char_offset))
      : (line.text_gold || "").length;

  const beforeText = line.text_gold || "";
  const beforeMarkers = clone(markers);
  const beforeFnAnchor = fn ? { id: fn.footnote_id, body_line_id: fn.body_line_id } : null;

  line.text_gold = beforeText.slice(0, offset) + symbol + beforeText.slice(offset);
  markers.splice(idx, 1);
  if (fn) fn.body_line_id = "";
  renumberFootnotes();

  pushUndo(`Unmark superscript '${symbol}' on ${line.line_id}`, () => {
    line.text_gold = beforeText;
    line.markers = beforeMarkers;
    if (fn && beforeFnAnchor) fn.body_line_id = beforeFnAnchor.body_line_id;
    renumberFootnotes();
    renderAll();
  });

  setStatus(`Unmarked superscript '${symbol}'; character returned to text.`);
  renderAll();
}

// ---------------------------------------------------------------------------
// Region renderers
// ---------------------------------------------------------------------------
function renderHeader() {
  headerContainer.innerHTML = "";
  const lines = currentPayload?.regions?.header || [];
  lines.forEach((line, idx) => {
    const card = buildLineCardSimple(line, "header", {
      showRemove: true,
      position: idx + 1,
      onRemove: () => {
        const removed = lines[idx];
        const removedClone = clone(removed);
        lines.splice(idx, 1);
        pushUndo(`Remove header line ${removedClone.line_id || idx + 1}`, () => {
          (currentPayload.regions.header || []).splice(idx, 0, removedClone);
          renderHeader();
        });
        renderHeader();
      },
    });
    card.classList.add("sort-item");
    headerContainer.appendChild(card);
  });
  attachSortable(headerContainer, lines, "header lines");
}

function renderBodyWithMarginalia() {
  bodyContainer.innerHTML = "";
  unanchoredMarginaliaContainer.innerHTML = "";

  const bodyLines = currentPayload?.regions?.body || [];
  const marginaliaLines = currentPayload?.regions?.marginalia || [];
  const cfg = editionConfig(currentEdition());
  const showMarginalia = cfg.hasMarginalia;

  // Group marginalia by anchored body_line_id (resolved via footnotes).
  const bodyToMarginalia = new Map();
  const unanchored = [];
  if (showMarginalia) {
    marginaliaLines.forEach((line) => {
      const anchor = resolveMarginaliaAnchor(line);
      if (anchor) {
        if (!bodyToMarginalia.has(anchor)) bodyToMarginalia.set(anchor, []);
        bodyToMarginalia.get(anchor).push(line);
      } else {
        unanchored.push(line);
      }
    });
  }

  // Unanchored rail at the top.
  if (showMarginalia && unanchored.length > 0) {
    const heading = document.createElement("div");
    heading.className = "unanchored-heading";
    heading.textContent = `Unanchored marginalia (${unanchored.length})`;
    unanchoredMarginaliaContainer.appendChild(heading);
    unanchoredMarginaliaContainer.appendChild(buildMarginaliaBlock(unanchored));
  }

  // Body rows: each row = body line + its marginalia block.
  bodyLines.forEach((line, idx) => {
    const row = document.createElement("div");
    row.className = "body-row sort-item";
    row.dataset.lineId = line.line_id || "";

    const bodyCell = document.createElement("div");
    bodyCell.className = "body-cell";
    bodyCell.appendChild(
      buildBodyLineCard(line, idx, {
        showRemove: true,
        onRemove: () => {
          const removedClone = clone(line);
          bodyLines.splice(idx, 1);
          renumberFootnotes();
          pushUndo(`Remove body line ${removedClone.line_id || idx + 1}`, () => {
            (currentPayload.regions.body || []).splice(idx, 0, removedClone);
            renumberFootnotes();
            renderAll();
          });
          renderAll();
        },
      })
    );

    const margCell = document.createElement("div");
    margCell.className = "marg-cell";
    if (showMarginalia) {
      const margForLine = bodyToMarginalia.get(line.line_id) || [];
      if (margForLine.length > 0) {
        margCell.appendChild(buildMarginaliaBlock(margForLine));
      }
    }

    row.appendChild(bodyCell);
    row.appendChild(margCell);
    bodyContainer.appendChild(row);
  });
  attachSortable(bodyContainer, bodyLines, "body lines", {
    onReorder: () => renumberFootnotes(),
  });
}

function renderFootnotes() {
  const cfg = editionConfig(currentEdition());
  const target = cfg.stickyFootnotes ? stickyFootnoteContainer : footnoteContainer;
  // Clear both so stale cards from the other edition layout don't linger.
  if (footnoteContainer) footnoteContainer.innerHTML = "";
  if (stickyFootnoteContainer) stickyFootnoteContainer.innerHTML = "";
  if (!target) return;
  const fns = currentPayload?.footnotes || [];
  if (fns.length === 0) {
    const empty = document.createElement("div");
    empty.className = "footnote-empty";
    empty.textContent = "No footnotes yet. Use \u201c+ Footnote here\u201d on a body line, or anchor a marginalia.";
    target.appendChild(empty);
    return;
  }
  fns.forEach((fn) => {
    const card = buildFootnoteCard(fn);
    card.classList.add("sort-item");
    target.appendChild(card);
  });
  attachSortable(target, fns, "footnotes", {
    onReorder: () => renumberFootnotes(),
  });
}

function renderCatchword() {
  catchwordContainer.innerHTML = "";
  const lines = currentPayload?.regions?.catchword || [];
  lines.forEach((line, idx) => {
    const card = buildLineCardSimple(line, "catchword", {
      showRemove: true,
      position: idx + 1,
      onRemove: () => {
        const removedClone = clone(lines[idx]);
        lines.splice(idx, 1);
        pushUndo(`Remove catchword ${removedClone.line_id || idx + 1}`, () => {
          (currentPayload.regions.catchword || []).splice(idx, 0, removedClone);
          renderCatchword();
        });
        renderCatchword();
      },
    });
    card.classList.add("sort-item");
    catchwordContainer.appendChild(card);
  });
  attachSortable(catchwordContainer, lines, "catchword lines");
}

// ---------------------------------------------------------------------------
// Brace diagrams: tree view/editor for phase3b/diagrams/diagram_*.json
// ---------------------------------------------------------------------------
let currentDiagrams = [];
let diagramDirty = false;
const diagramSection = document.getElementById("diagramSection");
const diagramContainer = document.getElementById("diagramContainer");
const saveDiagramBtn = document.getElementById("saveDiagramBtn");

function diagramLineIds() {
  const s = new Set();
  const walk = (n) => { (n.line_ids || []).forEach((l) => s.add(l)); (n.children || []).forEach(walk); };
  currentDiagrams.forEach((d) => walk(d.root));
  return s;
}

function markDiagramLines() {
  const owned = diagramLineIds();
  document.querySelectorAll(".line-card-body").forEach((card) => {
    const inDiagram = owned.has(card.dataset.lineId);
    card.classList.toggle("in-diagram", inDiagram);
    const head = card.querySelector(".line-head");
    const badge = card.querySelector(".diagram-badge");
    if (inDiagram && head && !badge) {
      const b = document.createElement("span");
      b.className = "diagram-badge";
      b.title = "This line is part of a brace diagram (see the Brace diagram section)";
      b.textContent = "⎧ diagram";
      head.appendChild(b);
    } else if (!inDiagram && badge) {
      badge.remove();
    }
  });
}

function jumpToLine(lineId) {
  const card = document.querySelector(`.line-card-body[data-line-id="${CSS.escape(lineId)}"]`);
  if (!card) return;
  card.scrollIntoView({ behavior: "smooth", block: "center" });
  card.classList.add("flash");
  setTimeout(() => card.classList.remove("flash"), 1500);
}

function nextNodeId(doc) {
  let max = 0;
  const walk = (n) => {
    const m = /_(\d+)$/.exec(n.node_id || "");
    if (m) max = Math.max(max, Number(m[1]));
    (n.children || []).forEach(walk);
  };
  walk(doc.root);
  return `${doc.diagram_id}_${String(max + 1).padStart(3, "0")}`;
}

function diagramNodeEl(doc, node, parent) {
  const kids = node.children || [];
  const wrap = document.createElement("div");
  wrap.className = kids.length ? "dg-row" : "dg-leaf-row";

  const labelCol = document.createElement("div");
  labelCol.className = kids.length ? "dg-label" : "dg-leaf";
  const ta = document.createElement("textarea");
  ta.className = "dg-text";
  ta.rows = Math.max(1, Math.ceil((node.text || "").length / (kids.length ? 34 : 95)));
  ta.value = node.text || "";
  ta.addEventListener("input", () => {
    node.text = ta.value;
    diagramDirty = true;
    markDirty();
  });
  labelCol.appendChild(ta);

  const meta = document.createElement("div");
  meta.className = "dg-meta";
  const thisPage = currentPayload?.page_id;
  (node.line_ids || []).forEach((lid) => {
    const chip = document.createElement("button");
    chip.type = "button";
    const [pg, , ln] = lid.split("_");
    const here = pg === thisPage;
    chip.className = "dg-chip" + (here ? "" : " dg-chip-other");
    chip.textContent = here ? ln : `${pg}·${ln}`;
    chip.title = here ? `Jump to body line ${lid}` : `Printed on ${pg} (${lid})`;
    if (here) chip.addEventListener("click", () => jumpToLine(lid));
    meta.appendChild(chip);
  });
  const add = document.createElement("button");
  add.type = "button";
  add.className = "dg-act";
  add.textContent = "+ child";
  add.title = "Add a braced child under this node";
  add.addEventListener("click", () => {
    (node.children = node.children || []).push({ node_id: nextNodeId(doc), text: "", line_ids: [] });
    diagramDirty = true; markDirty(); renderDiagrams();
  });
  meta.appendChild(add);
  if (parent) {
    const del = document.createElement("button");
    del.type = "button";
    del.className = "dg-act dg-act-del";
    del.textContent = "✕";
    del.title = "Delete this node and everything under it";
    del.addEventListener("click", () => {
      if (!window.confirm(`Delete this node${kids.length ? " and its children" : ""}?`)) return;
      parent.children = parent.children.filter((c) => c !== node);
      if (!parent.children.length) delete parent.children;
      diagramDirty = true; markDirty(); renderDiagrams();
    });
    meta.appendChild(del);
  }
  labelCol.appendChild(meta);
  wrap.appendChild(labelCol);

  if (kids.length) {
    const kidsEl = document.createElement("div");
    kidsEl.className = "dg-kids";
    kids.forEach((k) => kidsEl.appendChild(diagramNodeEl(doc, k, node)));
    wrap.appendChild(kidsEl);
  }
  return wrap;
}

function renderDiagrams() {
  if (!diagramContainer) return;
  diagramContainer.innerHTML = "";
  diagramSection.hidden = currentDiagrams.length === 0;
  currentDiagrams.forEach((doc) => {
    const box = document.createElement("div");
    box.className = "dg";
    const title = document.createElement("div");
    title.className = "dg-title";
    title.textContent = `${doc.diagram_id}${doc.title ? " — " + doc.title : ""}  (pages ${(doc.pages || []).join(", ")})`;
    box.appendChild(title);
    const rootEl = diagramNodeEl(doc, doc.root, null);
    rootEl.classList.add("dg-root");
    box.appendChild(rootEl);
    diagramContainer.appendChild(box);
  });
  markDiagramLines();
}

async function loadDiagrams(pageId) {
  currentDiagrams = [];
  diagramDirty = false;
  try {
    const res = await fetch(`/api/diagrams/${pageId}${currentEditionQuery()}`);
    if (res.ok) currentDiagrams = (await res.json()).diagrams || [];
  } catch (err) {
    setStatus(`Could not load diagrams: ${err}`, true);
  }
  renderDiagrams();
}

async function saveDiagrams() {
  if (!diagramDirty) return 0;
  let total = 0;
  for (const doc of currentDiagrams) {
    const res = await fetch(`/api/diagram/${encodeURIComponent(doc.diagram_id)}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(doc),
    });
    const data = await res.json();
    if (!res.ok || !data.ok) throw new Error((data.errors || ["Diagram save failed"]).join(" | "));
    total += data.edits_recorded || 0;
  }
  diagramDirty = false;
  return total;
}

if (saveDiagramBtn) {
  saveDiagramBtn.addEventListener("click", async () => {
    try {
      const n = await saveDiagrams();
      setStatus(`Diagram saved (${n} edits logged)`);
    } catch (err) {
      setStatus(String(err), true);
    }
  });
}

function renderAll() {
  if (!currentPayload) return;
  applyEditionLayout();
  renderHeader();
  renderBodyWithMarginalia();
  renderFootnotes();
  renderCatchword();
  markDiagramLines();
}

function applyEditionLayout() {
  const cfg = editionConfig(currentEdition());
  // Toggle a class on <body> so CSS can target the layout variant.
  document.body.classList.toggle("layout-1847", !cfg.hasMarginalia);
  document.body.classList.toggle("layout-1687", cfg.hasMarginalia);
  // Show/hide marginalia rail container; the renderer also checks the flag,
  // but hiding the empty container avoids leaving a gap above the body grid.
  if (unanchoredMarginaliaContainer) {
    unanchoredMarginaliaContainer.hidden = !cfg.hasMarginalia;
  }
  // Inline footnote section vs. sticky pane at bottom.
  if (footnoteSection) footnoteSection.hidden = cfg.stickyFootnotes;
  if (stickyFootnoteSection) stickyFootnoteSection.hidden = !cfg.stickyFootnotes;
  // Edition badge in meta-card.
  if (metaEditionBadge) {
    metaEditionBadge.textContent = cfg.label;
    metaEditionBadge.dataset.edition = currentEdition();
  }
}

// ---------------------------------------------------------------------------
// Page meta binding
// ---------------------------------------------------------------------------
function bindMeta(payload) {
  const meta = payload.meta || (payload.meta = {});
  metaPageNum.value = String(payload.page_num || "");
  metaPrintedPageNum.value = String(payload.printed_page_num || "");
  metaReadingOrderIndex.value = Number.isFinite(payload.reading_order_index)
    ? String(payload.reading_order_index)
    : "";
  metaSectionId.value = String(payload.section_id || "");
  metaSourcePdf.value = String(payload.source_pdf || "");
  metaReviewer.value = DEFAULT_REVIEWER;
  metaAnnotationStatus.value = meta.annotation_status || "";
  metaReviewStatus.value = meta.review_status || "draft";
  metaNotes.value = meta.notes || "";
  metaOcrPageSummary.value = meta.ocr_page_summary || "";

  metaOcrEngine.textContent = meta.ocr_engine || "\u2014";
  metaOcrModel.textContent = meta.ocr_provider_model || "\u2014";
  metaOcrLang.textContent = (meta.ocr_lang || []).join(", ") || "\u2014";

  metaPageNum.oninput = () => {
    const v = parseInt(metaPageNum.value, 10);
    payload.page_num = Number.isFinite(v) ? v : payload.page_num;
    markDirty();
  };
  metaPrintedPageNum.oninput = () => {
    payload.printed_page_num = metaPrintedPageNum.value;
    markDirty();
  };
  metaReadingOrderIndex.oninput = () => {
    const raw = metaReadingOrderIndex.value;
    if (raw === "") {
      delete payload.reading_order_index;
    } else {
      const v = parseInt(raw, 10);
      if (Number.isFinite(v)) payload.reading_order_index = v;
    }
    markDirty();
  };
  metaSectionId.oninput = () => {
    const v = metaSectionId.value.trim();
    if (v === "") delete payload.section_id;
    else payload.section_id = v;
    markDirty();
  };
  metaSourcePdf.oninput = () => { payload.source_pdf = metaSourcePdf.value; markDirty(); };
  metaAnnotationStatus.oninput = () => { meta.annotation_status = metaAnnotationStatus.value; markDirty(); };
  metaReviewStatus.onchange = () => { meta.review_status = metaReviewStatus.value; markDirty(); };
  metaNotes.oninput = () => { meta.notes = metaNotes.value; markDirty(); };
  metaOcrPageSummary.oninput = () => { meta.ocr_page_summary = metaOcrPageSummary.value; markDirty(); };
}

// ---------------------------------------------------------------------------
// Load / Save
// ---------------------------------------------------------------------------
async function applyPayload(pageId, payload) {
  currentPayload = payload;
  normalizePayload(currentPayload);
  applyDefaultReviewer(currentPayload);
  renumberFootnotes();
  // The viewer shows the page's own source_pdf (/pdfjs/<page_id>), so the
  // OCR-bar PDF box must name that file, not a file guessed from the edition.
  const pagePdf = pdfBasename(currentPayload.source_pdf);
  const pdfKnown = !!pagePdf && (!!PDF_METADATA[pagePdf] || pdfInDropdown(pagePdf));
  if (!currentPayload.edition && pdfKnown) {
    // The page's PDF determines its edition; no need to ask.
    currentPayload.edition = inferPdfMetadata(pagePdf).edition;
    setStatus(`Edition taken from this page's PDF (${pagePdf}); saved with the page on next Save.`);
  } else if (!currentPayload.edition) {
    // No PDF recorded (or an unrecognised one): only now ask.
    const picked = await chooseEditionInteractive({
      title: "Select edition for this page",
      pdfName: pagePdf,
    });
    currentPayload.edition = picked || DEFAULT_EDITION;
  }
  if (!pagePdf || !syncOcrBarToPagePdf(pagePdf)) {
    syncOcrBarToEdition(currentPayload.edition);
  }
  bindMeta(currentPayload);
  renderAll();
  await loadDiagrams(currentPayload.page_id || pageId);
  clearUndoStack();
  clearDirty();

  const parsed = Number(currentPayload.page_num);
  const fallback = Number(String(pageId || "").replace(/^p/, ""));
  const pdfPageNum = Number.isFinite(parsed) && parsed > 0 ? parsed
    : (Number.isFinite(fallback) && fallback > 0 ? fallback : 1);

  // The viewer shows the page's own PDF. When that file is in 00_source_pdf/
  // (the dropdown list), open it by name, the same way the OCR bar does: a
  // page with no file on disk yet (a stub) still displays, and paging within
  // one PDF doesn't reload it. Otherwise let the server resolve the page's
  // recorded path (only works for pages saved on disk).
  const sourcePdfKey = String(currentPayload.source_pdf || "");
  const viewerPdf = pdfBasename(sourcePdfKey);
  if (viewerPdf && pdfInDropdown(viewerPdf)) {
    showSourcePdfPage(viewerPdf, pdfPageNum);
  } else {
    if (!pdfFrame.src || currentPdfSource !== sourcePdfKey) {
      currentPdfSource = sourcePdfKey;
      const editionParam = currentEditionQuery().replace("?", "&");
      pdfFrame.src = `/pdfjs/${pageId}?page=${pdfPageNum}${editionParam}#page=${pdfPageNum}`;
    } else {
      pdfFrame.contentWindow?.postMessage({ type: "setPage", page: pdfPageNum }, window.location.origin);
    }
    updatePdfPaneHeader(sourcePdfKey, pdfPageNum);
  }
}

// /api/page reads and writes are scoped by edition via the ?edition=
// query parameter so a Whitaker p0001 doesn't collide with an Ussher
// p0001 on disk. The edition is derived from the currently selected
// PDF (see inferPdfMetadata + the OCR-bar wiring below).
function currentEditionQuery() {
  return corpusQuery(currentInferredEdition(), currentInferredPart());
}

async function loadPage(pageId) {
  try {
    setStatus("Loading...");
    const res = await fetch(`/api/page/${pageId}${currentEditionQuery()}`);
    if (!res.ok) throw new Error(`Load failed: ${res.status}`);
    const payload = await res.json();
    await applyPayload(pageId, payload);
    setStatus(`Loaded ${pageId}`);
  } catch (err) {
    setStatus(String(err), true);
  }
}

async function savePage() {
  if (!currentPayload) return;
  try {
    const pageId = pageSelect.value;
    // Save guard: refuse to write if the editor's page_id doesn't match the
    // selector. This prevents a split state (caused by a partial sync) from
    // overwriting a different page's file with the wrong content.
    const editorPageId = String(currentPayload.page_id || "");
    if (editorPageId && editorPageId !== pageId) {
      throw new Error(
        `Refusing to save: editor shows ${editorPageId} but page selector is ${pageId}. Reload the correct page before saving.`
      );
    }
    setStatus("Saving...");
    applyDefaultReviewer(currentPayload);
    applySeq(currentPayload);
    const res = await fetch(`/api/page/${pageId}${currentEditionQuery()}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(clone(currentPayload)),
    });
    const data = await res.json();
    if (!res.ok || !data.ok) {
      const errors = (data.errors || ["Save failed"]).join(" | ");
      throw new Error(errors);
    }
    if (data.meta && currentPayload?.meta) {
      currentPayload.meta = { ...currentPayload.meta, ...data.meta };
    }
    const editsCount = data.edits_recorded ?? 0;
    const diagramEdits = await saveDiagrams();
    const saved = `Saved ${pageId} (${editsCount} edits logged${diagramEdits ? `, ${diagramEdits} diagram edits` : ""})`;
    const warnings = data.warnings || [];
    if (warnings.length) {
      setStatus(`${saved}. WARNING: page is locked but these are not, so translation would skip them: ${warnings.join("; ")}`, true);
    } else {
      setStatus(saved);
    }
    clearDirty();
    clearUndoStack();
  } catch (err) {
    setStatus(String(err), true);
  }
}

loadBtn.addEventListener("click", () => loadPage(pageSelect.value));
saveBtn.addEventListener("click", savePage);
if (undoBtn) undoBtn.addEventListener("click", performUndo);

addHeaderBtn.addEventListener("click", () => {
  if (!currentPayload) return;
  const ord = getNextOrdinal("header");
  currentPayload.regions.header.push(
    createEmptyLine(currentPayload.page_id || pageSelect.value, "header", ord)
  );
  markDirty();
  renderHeader();
});

document.getElementById("confirmLayoutBtn")?.addEventListener("click", confirmPageLayout);

addBodyBtn.addEventListener("click", () => {
  if (!currentPayload) return;
  const ord = getNextOrdinal("body");
  currentPayload.regions.body.push(
    createEmptyLine(currentPayload.page_id || pageSelect.value, "body", ord)
  );
  markDirty();
  renderBodyWithMarginalia();
});

addFootnoteBtn.addEventListener("click", () => addFootnoteAnchored(""));

addCatchwordBtn.addEventListener("click", () => {
  if (!currentPayload) return;
  const ord = getNextOrdinal("catchword");
  currentPayload.regions.catchword.push(
    createEmptyLine(currentPayload.page_id || pageSelect.value, "catchword", ord)
  );
  markDirty();
  renderCatchword();
});

// ---------------------------------------------------------------------------
// Formatting bar (superscript selection)
// ---------------------------------------------------------------------------
if (superscriptSelectionBtn) {
  // Don't steal focus on mousedown so the active input's selection survives.
  superscriptSelectionBtn.addEventListener("mousedown", (e) => e.preventDefault());
  superscriptSelectionBtn.addEventListener("click", superscriptSelection);
}

document.addEventListener("keydown", (event) => {
  if (event.ctrlKey && event.key.toLowerCase() === "s") {
    event.preventDefault();
    savePage();
    return;
  }
  if (event.ctrlKey && !event.shiftKey && event.key.toLowerCase() === "z") {
    // Don't hijack undo inside textarea/input — let the browser do native
    // text-edit undo. Only intercept when focus is outside an editable.
    const tag = (document.activeElement && document.activeElement.tagName) || "";
    const editable = tag === "INPUT" || tag === "TEXTAREA" || (document.activeElement && document.activeElement.isContentEditable);
    if (!editable) {
      event.preventDefault();
      performUndo();
    }
    return;
  }
  if (event.altKey && event.key.toLowerCase() === "s") {
    event.preventDefault();
    superscriptSelection();
  }
});

if (window.__PAGES__ && window.__PAGES__.length > 0) {
  pageSelect.value = window.__PAGES__[0];
  loadPage(window.__PAGES__[0]);
}

// ---------------------------------------------------------------------------
// OCR-from-UI controls
// ---------------------------------------------------------------------------
const ocrPdfSelect = document.getElementById("ocrPdfSelect");
const ocrPageInput = document.getElementById("ocrPageInput");
const ocrOverwrite = document.getElementById("ocrOverwrite");
const ocrRunBtn = document.getElementById("ocrRunBtn");
const ocrStatus = document.getElementById("ocrStatus");

// Record the edition implied by the currently selected PDF, and return the
// inferred (edition, part) so callers don't have to re-derive it.
function applyInferredEditionFromPdf() {
  const pdfName = ocrPdfSelect ? ocrPdfSelect.value : "";
  const meta = inferPdfMetadata(pdfName);
  ocrBarEdition = meta.edition;
  ocrBarPart = meta.part;
  return meta;
}

// Whitaker pages live in their own annotations subdirectory, so the
// top-of-page page selector needs to refetch the page list scoped to
// the current edition. Part 1 (no subdir) uses the flat list.
async function refreshPageSelectForEdition(editionKey) {
  if (!pageSelect) return;
  const url = `/api/pages${corpusQuery(editionKey, currentInferredPart())}`;
  try {
    const res = await fetch(url);
    if (!res.ok) return;
    const data = await res.json();
    const pages = data.pages || [];
    const previousValue = pageSelect.value;
    pageSelect.innerHTML = "";
    for (const p of pages) {
      const opt = document.createElement("option");
      opt.value = p; opt.textContent = p;
      pageSelect.appendChild(opt);
    }
    if (pages.includes(previousValue)) {
      pageSelect.value = previousValue;
    }
  } catch (err) {
    /* non-fatal: leave the existing page list in place */
  }
}

// Basename of a payload's source_pdf ("00_source_pdf/X.pdf" or "C:\...\X.pdf" -> "X.pdf").
function pdfBasename(sourcePdf) {
  const s = String(sourcePdf || "").trim();
  if (!s) return "";
  const parts = s.split(/[\\/]/);
  return parts[parts.length - 1];
}

// Point the OCR-bar PDF dropdown at a specific file, if it is in the list.
// Returns true on success. Does not fire "change" (no reload side effects).
function pdfInDropdown(pdfName) {
  const pdfSel = document.getElementById("ocrPdfSelect");
  return !!pdfName && !!pdfSel && Array.from(pdfSel.options).some((o) => o.value === pdfName);
}

function selectPdfInDropdown(pdfName) {
  const pdfSel = document.getElementById("ocrPdfSelect");
  if (!pdfInDropdown(pdfName)) return false;
  pdfSel.value = pdfName;
  try {
    if (typeof localStorage !== "undefined") localStorage.setItem(PDF_LS_KEY, pdfName);
  } catch (e) { /* ignore */ }
  applyInferredEditionFromPdf();
  return true;
}

// Make the OCR bar show the PDF the viewer is actually displaying: the
// page's own source_pdf. Returns true when the dropdown could be matched.
function syncOcrBarToPagePdf(sourcePdf) {
  const name = pdfBasename(sourcePdf);
  if (!name) return false;
  const pdfSel = document.getElementById("ocrPdfSelect");
  if (!pdfSel || pdfSel.options.length === 0) return false;   // list not loaded yet
  const before = currentEditionQuery();
  if (!selectPdfInDropdown(name)) {
    setStatus(`This page's PDF is not in 00_source_pdf/: ${name}`, true);
    return false;
  }
  if (currentEditionQuery() !== before) refreshPageSelectForEdition(currentInferredEdition());
  return true;
}

// Sync the OCR-bar PDF dropdown and recorded edition to a given edition key.
// Called after the edition-chooser modal resolves so the OCR bar stays
// consistent with the per-page edition the user just picked. When the page
// names its own PDF (``preferredPdf``), that file wins over the edition guess.
function syncOcrBarToEdition(editionKey, preferredPdf) {
  if (!editionKey || !EDITIONS[editionKey]) return;
  const preferredName = pdfBasename(preferredPdf);
  if (preferredName && selectPdfInDropdown(preferredName)) {
    refreshPageSelectForEdition(editionKey);
    return;
  }
  const pdfSel = document.getElementById("ocrPdfSelect");
  let matched = false;
  if (pdfSel && pdfSel.options.length > 0) {
    for (const opt of pdfSel.options) {
      if (inferPdfMetadata(opt.value).edition === editionKey) {
        pdfSel.value = opt.value;
        matched = true;
        break;
      }
    }
  }
  if (matched) {
    applyInferredEditionFromPdf();
  } else {
    ocrBarEdition = editionKey;
    ocrBarPart = "";
  }
  refreshPageSelectForEdition(editionKey);
}

// ---------------------------------------------------------------------------
// Edition chooser modal (shown when loading a page with no edition recorded
// or when the user clicks "Change..." in the meta card).
// ---------------------------------------------------------------------------
let _editionChooserResolver = null;

function chooseEditionInteractive({ title, currentValue, pdfName } = {}) {
  if (!editionChooserModal) return Promise.resolve(DEFAULT_EDITION);
  const titleEl = document.getElementById("editionChooserTitle");
  if (titleEl && title) titleEl.textContent = title;
  const pdfEl = document.getElementById("editionChooserPdf");
  if (pdfEl) {
    pdfEl.textContent = pdfName ? `This page comes from: ${pdfName}` : "";
    pdfEl.hidden = !pdfName;
  }
  const initial = EDITIONS[currentValue] ? currentValue : DEFAULT_EDITION;
  editionChooserModal.querySelectorAll('input[name="editionChoice"]').forEach((r) => {
    r.checked = r.value === initial;
  });
  editionChooserModal.hidden = false;
  return new Promise((resolve) => {
    _editionChooserResolver = resolve;
  });
}

function closeEditionChooser(value) {
  if (!editionChooserModal) return;
  editionChooserModal.hidden = true;
  const resolve = _editionChooserResolver;
  _editionChooserResolver = null;
  if (resolve) resolve(value);
}

if (editionChooserConfirmBtn) {
  editionChooserConfirmBtn.addEventListener("click", () => {
    const picked = editionChooserModal.querySelector('input[name="editionChoice"]:checked');
    closeEditionChooser(picked ? picked.value : DEFAULT_EDITION);
  });
}
if (editionChooserCancelBtn) {
  editionChooserCancelBtn.addEventListener("click", () => closeEditionChooser(null));
}
if (editionChooserModal) {
  editionChooserModal.addEventListener("click", (event) => {
    if (event.target === editionChooserModal) closeEditionChooser(null);
  });
}

if (metaEditionChangeBtn) {
  metaEditionChangeBtn.addEventListener("click", async () => {
    if (!currentPayload) return;
    const picked = await chooseEditionInteractive({
      title: "Change edition for this page",
      currentValue: currentEdition(),
    });
    if (!picked || picked === currentEdition()) return;
    currentPayload.edition = picked;
    markDirty();
    renderAll();
    // The viewer still shows the page's own PDF; only re-point the box when
    // the page records none.
    if (!pdfBasename(currentPayload.source_pdf)) syncOcrBarToEdition(picked);
    setStatus(`Edition changed to ${editionConfig(picked).label} (unsaved)`);
  });
}

// "+ Footnote" in the sticky pane uses the same flow as the inline button.
const addStickyFootnoteBtn = document.getElementById("addStickyFootnoteBtn");
if (addStickyFootnoteBtn) {
  addStickyFootnoteBtn.addEventListener("click", () => addFootnoteAnchored(""));
}

function setOcrStatus(msg, isError = false) {
  if (!ocrStatus) return;
  ocrStatus.textContent = msg;
  ocrStatus.style.color = isError ? "#c0392b" : "";
}

async function loadSourcePdfList() {
  if (!ocrPdfSelect) return;
  try {
    const res = await fetch("/api/source-pdfs");
    const data = await res.json();
    const pdfs = data.pdfs || [];
    ocrPdfSelect.innerHTML = "";
    if (pdfs.length === 0) {
      const opt = document.createElement("option");
      opt.textContent = "(no PDFs in 00_source_pdf/)";
      opt.value = "";
      ocrPdfSelect.appendChild(opt);
      return;
    }
    for (const name of pdfs) {
      const opt = document.createElement("option");
      opt.value = name;
      opt.textContent = name;
      ocrPdfSelect.appendChild(opt);
    }
    // Restore the last-picked PDF so reload returns the user to the
    // document they were last working on (which in turn pins the
    // inferred edition).
    try {
      const saved = typeof localStorage !== "undefined"
        ? localStorage.getItem(PDF_LS_KEY) || ""
        : "";
      if (saved && pdfs.includes(saved)) {
        ocrPdfSelect.value = saved;
      }
    } catch (e) { /* ignore */ }
  } catch (err) {
    setOcrStatus(`PDF list failed: ${err}`, true);
  }
}

async function pollOcrJob(jobId, pageId) {
  const start = Date.now();
  while (true) {
    await new Promise((r) => setTimeout(r, 4000));
    const res = await fetch(`/api/ocr/status/${jobId}`);
    if (!res.ok) throw new Error(`status fetch failed: ${res.status}`);
    const job = await res.json();
    const elapsed = Math.round((Date.now() - start) / 1000);
    setOcrStatus(`${job.state} (${elapsed}s): ${job.message || ""}`);
    if (job.state === "done") return job;
    if (job.state === "error") throw new Error(job.message || "OCR job failed");
  }
}

async function runOcr(forceOverwrite) {
  const pdf = ocrPdfSelect?.value;
  const page = parseInt(ocrPageInput?.value || "0", 10);
  // Edition and part are derived from the chosen PDF; the user no
  // longer picks them separately.
  const meta = inferPdfMetadata(pdf || "");
  const edition = meta.edition;
  const part = meta.part;
  if (!pdf) { setOcrStatus("Pick a PDF first.", true); return; }
  if (!Number.isFinite(page) || page < 1) { setOcrStatus("Page must be a positive integer.", true); return; }

  ocrRunBtn.disabled = true;
  setOcrStatus("Starting...");
  try {
    const res = await fetch("/api/ocr/start", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pdf, page, part, edition, overwrite: !!(forceOverwrite || ocrOverwrite?.checked) }),
    });
    const data = await res.json().catch(() => ({}));
    if (res.status === 409 && data.error === "annotation_exists") {
      const proceed = window.confirm(`${data.message}\n\nOverwrite the existing annotation?`);
      if (!proceed) { setOcrStatus("Cancelled."); return; }
      ocrRunBtn.disabled = false;
      return runOcr(true);
    }
    if (!res.ok || !data.ok) throw new Error(data.error || data.message || `HTTP ${res.status}`);

    const { job_id: jobId, page_id: pageId } = data;
    setOcrStatus(`Queued (${pageId})`);
    const finalJob = await pollOcrJob(jobId, pageId);
    setOcrStatus(`Done: ${finalJob.message || pageId}`);

    const pagesUrl = `/api/pages${corpusQuery(edition, part)}`;
    const pagesRes = await fetch(pagesUrl);
    const pagesData = await pagesRes.json();
    const pages = pagesData.pages || [];
    pageSelect.innerHTML = "";
    for (const p of pages) {
      const opt = document.createElement("option");
      opt.value = p; opt.textContent = p;
      pageSelect.appendChild(opt);
    }
    if (pages.includes(pageId)) {
      pageSelect.value = pageId;
      await loadPage(pageId);
    }
  } catch (err) {
    setOcrStatus(String(err.message || err), true);
  } finally {
    ocrRunBtn.disabled = false;
  }
}

if (ocrRunBtn) {
  ocrRunBtn.addEventListener("click", () => runOcr(false));
  loadSourcePdfList().then(() => {
    // If a page has already loaded, it owns the viewer: point the box at
    // that page's PDF and leave the viewer alone (startup race: the page
    // load and this list fetch run in parallel).
    const loadedPdf = currentPayload ? pdfBasename(currentPayload.source_pdf) : "";
    if (loadedPdf && syncOcrBarToPagePdf(loadedPdf)) return;
    // Otherwise apply the restored last-picked PDF: inferred edition,
    // page selector scope, and the PDF preview pane.
    const meta = applyInferredEditionFromPdf();
    if (meta && meta.edition !== DEFAULT_EDITION) {
      refreshPageSelectForEdition(meta.edition);
    }
    previewOcrSelection();
  });
}

// PDF change is now the user-facing knob: when it fires, persist the
// new PDF, record the inferred edition, and re-scope the page
// selector to whichever corpus the new PDF belongs to.
if (ocrPdfSelect) {
  ocrPdfSelect.addEventListener("change", () => {
    try {
      if (typeof localStorage !== "undefined") {
        localStorage.setItem(PDF_LS_KEY, ocrPdfSelect.value || "");
      }
    } catch (e) { /* ignore */ }
    const meta = applyInferredEditionFromPdf();
    if (meta) {
      refreshPageSelectForEdition(meta.edition);
    }
  });
}

// Show page `page` of 00_source_pdf/<pdfName> in the viewer. Keyed by file
// name, so moving between pages of one PDF re-pages the open viewer instead
// of reloading the whole file.
function showSourcePdfPage(pdfName, page) {
  if (!pdfFrame || !pdfName) return;
  const safePage = Number.isFinite(page) && page > 0 ? page : 1;
  const previewKey = `source-pdf:${pdfName}`;
  if (currentPdfSource !== previewKey) {
    currentPdfSource = previewKey;
    pdfFrame.src = `/pdfjs-source?pdf=${encodeURIComponent(pdfName)}&page=${safePage}#page=${safePage}`;
  } else {
    pdfFrame.contentWindow?.postMessage({ type: "setPage", page: safePage }, window.location.origin);
  }
  updatePdfPaneHeader(pdfName, safePage);
}

function previewOcrSelection() {
  if (!ocrPdfSelect || !pdfFrame) return;
  const pdfName = String(ocrPdfSelect.value || "").trim();
  if (!pdfName) return;
  const page = parseInt(ocrPageInput?.value || "1", 10);
  showSourcePdfPage(pdfName, page);
}

// ---------------------------------------------------------------------------
// JSON sync: when the OCR-bar page selector changes, also load the matching
// annotation JSON (if it exists) or render an empty stub. Keeps the top
// `pageSelect` in sync. Skipped silently when the editor is dirty unless the
// user confirms; on cancel, OCR-bar inputs revert to their last committed
// values.
// ---------------------------------------------------------------------------
let _lastOcrPdf = ocrPdfSelect ? String(ocrPdfSelect.value || "") : "";
let _lastOcrPage = ocrPageInput ? String(ocrPageInput.value || "") : "";

function pageIdFromOcrInputs() {
  const n = parseInt(ocrPageInput?.value || "0", 10);
  if (!Number.isFinite(n) || n < 1) return null;
  return `p${String(n).padStart(4, "0")}`;
}

function ensurePageSelectOption(pageId) {
  if (!pageSelect) return;
  const exists = Array.from(pageSelect.options).some((o) => o.value === pageId);
  if (!exists) {
    const opt = document.createElement("option");
    opt.value = pageId;
    opt.textContent = pageId;
    pageSelect.appendChild(opt);
  }
  pageSelect.value = pageId;
}

function buildStubPayload(pageId, pageNum) {
  const inferred = currentInferredEdition();
  const edition = EDITIONS[inferred] ? inferred : "";
  return {
    page_id: pageId,
    page_num: pageNum,
    source_pdf: String(ocrPdfSelect?.value || ""),
    edition,
    meta: {
      annotation_status: "stub",
      review_status: "draft",
      reviewer: "",
      notes: "",
      ocr_page_summary: "",
    },
    regions: { header: [], body: [], marginalia: [], catchword: [] },
    footnotes: [],
  };
}

let _syncSeq = 0;

async function syncJsonToOcrSelection() {
  const pageId = pageIdFromOcrInputs();
  if (!pageId) return;
  const selectedPdf = String(ocrPdfSelect?.value || "");
  if (pageSelect && pageSelect.value === pageId
      && pdfBasename(currentPayload?.source_pdf) === selectedPdf) {
    // Already showing this page; record committed values and exit.
    _lastOcrPdf = String(ocrPdfSelect?.value || "");
    _lastOcrPage = String(ocrPageInput?.value || "");
    return;
  }

  // Dirty-buffer guard: prompt the user before discarding unsaved edits.
  if (isDirty) {
    const ok = window.confirm(
      `You have unsaved edits. Discard them and load ${pageId}?`
    );
    if (!ok) {
      // Revert OCR-bar inputs and PDF preview.
      if (ocrPdfSelect) ocrPdfSelect.value = _lastOcrPdf;
      if (ocrPageInput) ocrPageInput.value = _lastOcrPage;
      previewOcrSelection();
      return;
    }
  }

  const mySeq = ++_syncSeq;
  const pageNum = parseInt(ocrPageInput?.value || "0", 10);
  let payload = null;
  let isStub = false;
  let otherPdf = "";
  try {
    const res = await fetch(`/api/page/${pageId}${currentEditionQuery()}`);
    if (mySeq !== _syncSeq) return; // stale: a newer sync started
    if (res.ok) {
      payload = await res.json();
      if (mySeq !== _syncSeq) return;
      // Part 1 and PDFs without their own folder share one set of
      // page_pNNNN.json names. A file recorded against another PDF is not
      // this page: show the picked PDF with an empty stub instead of jumping
      // to the other PDF. (The server refuses to save the stub over it.)
      const filePdf = pdfBasename(payload.source_pdf);
      if (filePdf && selectedPdf && filePdf !== selectedPdf) {
        otherPdf = filePdf;
        payload = buildStubPayload(pageId, pageNum);
        isStub = true;
      }
    } else if (res.status === 404) {
      payload = buildStubPayload(pageId, pageNum);
      isStub = true;
    } else {
      throw new Error(`Load failed: ${res.status}`);
    }
  } catch (err) {
    if (mySeq !== _syncSeq) return;
    setStatus(String(err), true);
    return;
  }

  // Apply payload first; only mutate the page selector and commit
  // "last known good" inputs if the render succeeds. Prevents split state
  // (selector pointing at p0021 while editor still holds p0020) which would
  // cause Save to overwrite the wrong file.
  try {
    await applyPayload(pageId, payload);
  } catch (err) {
    if (mySeq !== _syncSeq) return;
    console.error("applyPayload failed for", pageId, err);
    setStatus(`Render failed for ${pageId}: ${err.message || err}`, true);
    // Revert OCR-bar inputs so the user isn't left with a misleading state.
    if (ocrPdfSelect) ocrPdfSelect.value = _lastOcrPdf;
    if (ocrPageInput) ocrPageInput.value = _lastOcrPage;
    previewOcrSelection();
    return;
  }
  if (mySeq !== _syncSeq) return;

  ensurePageSelectOption(pageId);
  if (otherPdf) {
    setStatus(`Viewing ${selectedPdf} p.${pageNum} only: page_${pageId}.json holds ${otherPdf}, so Save and OCR are blocked for this page.`);
  } else {
    setStatus(isStub ? `New page ${pageId} (no annotation yet)` : `Loaded ${pageId}`);
  }

  _lastOcrPdf = String(ocrPdfSelect?.value || "");
  _lastOcrPage = String(ocrPageInput?.value || "");
}

if (ocrPdfSelect) ocrPdfSelect.addEventListener("change", previewOcrSelection);
if (ocrPdfSelect) ocrPdfSelect.addEventListener("change", syncJsonToOcrSelection);
if (ocrPageInput) {
  // Spinner clicks and arrow keys fire "input" then "change"; typing fires
  // "input" per keystroke and "change" on Enter or blur. Sync once per step:
  // "change" cancels the pending debounced "input" sync and syncs now.
  ocrPageInput.addEventListener("change", () => {
    clearTimeout(ocrPageInput._previewTimer);
    previewOcrSelection();
    syncJsonToOcrSelection();
  });
  ocrPageInput.addEventListener("input", () => {
    clearTimeout(ocrPageInput._previewTimer);
    ocrPageInput._previewTimer = setTimeout(() => {
      previewOcrSelection();
      syncJsonToOcrSelection();
    }, 120);
  });
}

// ---------------------------------------------------------------------------
// Pane resizer: drag to adjust editor / PDF split. Persists to localStorage.
// ---------------------------------------------------------------------------
(function initPaneResizer() {
  const resizer = document.getElementById("paneResizer");
  const layout = document.querySelector(".layout");
  if (!resizer || !layout) return;

  const STORAGE_KEY = "ussherInPaneSplit";
  const HANDLE_W = 6;
  const MIN_EDITOR = 320;
  const MIN_PDF = 280;

  function clampEditorWidth(px, totalWidth) {
    const max = Math.max(MIN_EDITOR, totalWidth - MIN_PDF - HANDLE_W);
    return Math.min(Math.max(px, MIN_EDITOR), max);
  }

  function applyWidth(px) {
    layout.style.setProperty("--editor-w", `${px}px`);
  }

  // Restore saved width on load (clamped to current viewport).
  try {
    const saved = parseFloat(localStorage.getItem(STORAGE_KEY) || "");
    if (Number.isFinite(saved) && saved > 0) {
      const w = clampEditorWidth(saved, layout.clientWidth);
      applyWidth(w);
    }
  } catch (e) { /* ignore */ }

  function startDrag(clientX) {
    const layoutRect = layout.getBoundingClientRect();
    document.body.classList.add("is-resizing");

    function onMove(ev) {
      const x = ev.touches ? ev.touches[0].clientX : ev.clientX;
      const px = clampEditorWidth(x - layoutRect.left, layoutRect.width);
      applyWidth(px);
    }
    function onUp() {
      document.body.classList.remove("is-resizing");
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("mouseup", onUp);
      window.removeEventListener("touchmove", onMove);
      window.removeEventListener("touchend", onUp);
      try {
        const cur = layout.style.getPropertyValue("--editor-w");
        const px = parseFloat(cur);
        if (Number.isFinite(px) && px > 0) localStorage.setItem(STORAGE_KEY, String(px));
      } catch (e) { /* ignore */ }
    }
    window.addEventListener("mousemove", onMove);
    window.addEventListener("mouseup", onUp);
    window.addEventListener("touchmove", onMove, { passive: false });
    window.addEventListener("touchend", onUp);
  }

  resizer.addEventListener("mousedown", (e) => { e.preventDefault(); startDrag(e.clientX); });
  resizer.addEventListener("touchstart", (e) => {
    if (!e.touches[0]) return;
    e.preventDefault();
    startDrag(e.touches[0].clientX);
  }, { passive: false });

  resizer.addEventListener("keydown", (e) => {
    const layoutW = layout.clientWidth;
    const cur = parseFloat(layout.style.getPropertyValue("--editor-w")) || layoutW * 0.6;
    let next = cur;
    if (e.key === "ArrowLeft") next = cur - 24;
    else if (e.key === "ArrowRight") next = cur + 24;
    else if (e.key === "Home") next = MIN_EDITOR;
    else if (e.key === "End") next = layoutW - MIN_PDF - HANDLE_W;
    else if (e.key === "Enter") next = layoutW * 0.6;
    else return;
    e.preventDefault();
    next = clampEditorWidth(next, layoutW);
    applyWidth(next);
    try { localStorage.setItem(STORAGE_KEY, String(next)); } catch (err) { /* ignore */ }
  });

  // Re-clamp on viewport resize so the saved width never traps a pane below its min.
  window.addEventListener("resize", () => {
    const cur = parseFloat(layout.style.getPropertyValue("--editor-w"));
    if (!Number.isFinite(cur) || cur <= 0) return;
    const w = clampEditorWidth(cur, layout.clientWidth);
    if (w !== cur) applyWidth(w);
  });
})();