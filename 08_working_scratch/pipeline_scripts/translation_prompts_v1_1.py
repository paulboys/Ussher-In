"""V1.1 — v1 with the scripture-quotation rule's source attribution corrected.

Identical to v1 (``translation_prompts.py``) in every respect except the
scripture-quotation hard rule. v1 tells the model "Ussher quotes the Vulgate";
the chapters 1-2 source review
(``08_working_scratch/phase3b/ch1_scripture_source_inventory.md``) showed that
is wrong — Ussher quotes Scripture in Latin from more than one version (Beza's
New Testament, Tremellius-Junius's Old Testament, and, in one case, the
Vulgate), adapted to his syntax. v1 is retained verbatim; this module is its
corrected sibling, bumped rather than edited in place.

Scope note: this is a LEGACY, non-production prompt. The prompt-level scripture
rule was never used in a reported run — scripture fidelity in the deployed
(sentence-level) pipeline is enforced by the glossary validator, not by the
prompt, and v1/v1.1 are reachable only via the line-level ``build_translation_prompt``
path, not through ``translate_sentences.py`` (which reads ``TRANSLATOR_BRIEF`` /
``HARD_RULES`` constants that this family does not define). The module exists to
preserve the corrected wording as a distinct version.

Public surface mirrors ``translation_prompts``; only ``build_translation_prompt``
differs.
"""

from __future__ import annotations

import translation_prompts as _v1

# Re-export v1's public surface unchanged; only build_translation_prompt is
# overridden below.
from translation_prompts import (  # noqa: F401
    LEXICON_LATIN_HINTS,
    LEXICON_GREEK_HINTS,
    LEXICON_PROFILES,
    OUTPUT_CONTRACT,
    POLISH_OUTPUT_CONTRACT,
    build_marker_placement_prompt,
    build_polishing_prompt,
    contains_greek,
    _build_marker_lookup,
    _inject_markers,
)

# The scripture rule differs from v1 only in the source-attribution sentence;
# the remainder of the rule (and the rest of the prompt) is v1's. We build v1's
# prompt and swap this one fragment, so v1.1 stays in lock-step with any future
# non-scripture edits to v1.
_V1_SCRIPTURE_ATTRIBUTION = (
    "Scripture quotations — translate the Latin, never recite a "
    "remembered Bible. Ussher quotes the Vulgate, and he frequently "
    "argues FROM its precise wording. When a quoted passage is "
)
_CORRECTED_SCRIPTURE_ATTRIBUTION = (
    "Scripture quotations — translate the Latin, never recite a "
    "remembered Bible. Ussher quotes Scripture in Latin from more than "
    "one version (Beza's NT, Tremellius-Junius's OT, sometimes the "
    "Vulgate), and he frequently argues FROM the precise wording he "
    "prints. When a quoted passage is "
)


def build_translation_prompt(**kwargs) -> str:
    """Assemble the v1.1 prompt: v1 with the scripture-source attribution fixed."""
    prompt = _v1.build_translation_prompt(**kwargs)
    if _V1_SCRIPTURE_ATTRIBUTION not in prompt:
        raise RuntimeError(
            "translation_prompts_v1_1: expected v1 scripture-rule text not found; "
            "refusing to emit an unpatched prompt (has translation_prompts.py "
            "drifted from the pinned fragment?)"
        )
    return prompt.replace(
        _V1_SCRIPTURE_ATTRIBUTION, _CORRECTED_SCRIPTURE_ATTRIBUTION, 1
    )


__all__ = [
    "LEXICON_LATIN_HINTS",
    "LEXICON_GREEK_HINTS",
    "LEXICON_PROFILES",
    "OUTPUT_CONTRACT",
    "POLISH_OUTPUT_CONTRACT",
    "build_marker_placement_prompt",
    "build_polishing_prompt",
    "build_translation_prompt",
    "contains_greek",
    "_inject_markers",
    "_build_marker_lookup",
]
