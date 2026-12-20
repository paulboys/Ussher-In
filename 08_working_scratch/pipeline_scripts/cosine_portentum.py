"""Embedding cosine similarity for the *portentum* divergence (ch2).

The glossary's approved rendering of *portentum* (in Ussher's idol passages) is
"monstrosities". On the Capgrave sentence the two frontier models diverged:
Opus 4.8 wrote "prodigies" (BANNED), Gemini 3.1 wrote "marvels" (a third choice).
This measures, in sentence-embedding space, how far each model's word sits from
the desired term — both as bare words and held in a fixed carrier sentence.

CAVEAT: on THIS sentence (*portenta illa quae in vita Josephi refert Capgravius*
= Capgrave's marvellous tales) the approved "monstrosities" was scoped to a
DIFFERENT sense (Gildas' pagan idols), so "marvels" is arguably the better
rendering here. Cosine-to-"monstrosities" therefore measures distance to the
glossary term, not necessarily to the contextually-correct word.

Embedding model: sentence-transformers/all-MiniLM-L6-v2 (mean-pooled), cosine.
"""
from __future__ import annotations

import sys

import torch  # type: ignore
import torch.nn.functional as F  # type: ignore
from transformers import AutoModel, AutoTokenizer  # type: ignore

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def _embed(texts: list[str], tok, model) -> torch.Tensor:
    enc = tok(texts, padding=True, truncation=True, return_tensors="pt")
    with torch.no_grad():
        out = model(**enc)
    mask = enc["attention_mask"].unsqueeze(-1).float()
    summed = (out.last_hidden_state * mask).sum(1)
    counts = mask.sum(1).clamp(min=1e-9)
    return F.normalize(summed / counts, p=2, dim=1)


def _cos(a: torch.Tensor, b: torch.Tensor) -> float:
    return float((a * b).sum().item())


def main() -> int:
    print(f"Loading {MODEL} ...")
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModel.from_pretrained(MODEL).eval()

    desired, opus, gemini = "monstrosities", "prodigies", "marvels"

    # 1) bare words
    emb = _embed([desired, opus, gemini], tok, model)
    d, o, g = emb[0:1], emb[1:2], emb[2:3]
    print("\n=== bare-word cosine ===")
    print(f"  monstrosities vs prodigies (Opus)  : {_cos(d,o):.4f}")
    print(f"  monstrosities vs marvels   (Gemini): {_cos(d,g):.4f}")
    print(f"  prodigies     vs marvels           : {_cos(o,g):.4f}")

    # 2) in a fixed carrier sentence (isolates the swapped word)
    carrier = "Then follow those {} which Capgrave relates in the life of Joseph."
    sents = [carrier.format(w) for w in (desired, opus, gemini)]
    se = _embed(sents, tok, model)
    sd, so, sg = se[0:1], se[1:2], se[2:3]
    print("\n=== in-carrier-sentence cosine (only the target word varies) ===")
    print(f"  monstrosities vs prodigies (Opus)  : {_cos(sd,so):.4f}")
    print(f"  monstrosities vs marvels   (Gemini): {_cos(sd,sg):.4f}")
    print(f"  prodigies     vs marvels           : {_cos(so,sg):.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
