# Rare-term-ratio (proxy) — Ussher *Antiquitates* ch2

**This is an exploratory PROXY, not a replication of Zainaldin et al. (2026).** No lemmatizer (surface forms; rarity inflated) and no external Latin corpus (reference = the project's own locked Ussher pages; measures "rare within Ussher", a same-author proxy for "rare vs the LLM's training distribution"). Treat as directional only.

- ch2 body units scored: **60** (pp.46-68)
- 'rare' = whole-corpus surface frequency <= **2**
- rare_ratio: mean **0.508**, median 0.511, max 1.000, min 0.000

## Result: INCONCLUSIVE — the proxy is saturated

Mean rare_ratio is **0.508** — roughly half of every unit's content words are flagged 'rare'. That is saturation: the reference is ~10k tokens (vs Zainaldin's 10,000,000) and unlemmatized, so ordinary words that merely fail to recur (e.g. *veni*, *docui*, *guttae*) count as rare. A saturated ratio cannot discriminate, and the correlations confirm it — near zero, not Zainaldin's r = -.97. The single highest-rarity unit is just *Westmonaster* (Westminster): COMET 0.966, fidelity 5.0 — maximum rarity, near-perfect translation, the OPPOSITE of the rarity->failure pattern. **We draw no conclusion about a rarity/quality relationship in Ussher from this proxy; the null is a measurement limitation, not evidence.**

- vs Baker COMET (opus-4-8): {'n': 58, 'pearson_r': 0.01, 'spearman_rho': -0.111}
- vs author-fidelity content (v5): {'n': 60, 'pearson_r': -0.028, 'spearman_rho': -0.046}

*(Negative would mean higher rarity tracks lower quality, the Zainaldin direction. Baker-COMET conflates quality with Baker divergence, so content_fidelity vs the Latin is the cleaner analogue. Both are near zero.)*

A faithful test needs the two things this project lacks: **lemmatization** and an **external, large Latin reference corpus** (a Diorisis-equivalent). That is future work. Meanwhile the qualitative point below stands.

## Highest-rarity ch2 units (proxy-flagged — note they translate WELL)

| unit | rare_ratio | n_rare (proper) | COMET | content_fid | rare terms (freq) |
|---|---:|---|---:|---:|---|
| seg_p0066_s0001 | 1.000 | 1 (1) | 0.9662 | 5.0 | Westmonaster(1) |
| seg_p0050_s0004 | 0.889 | 8 (2) | 0.6948 | 5.0 | Fert(1), camisia(1), promissum(1), tenuerunt(1), Navigio(1), ceteri(1) |
| seg_p0066_s0004 | 0.833 | 5 (1) | 0.775 | 5.0 | Britones(1), veni(1), sepelivi(1), docui(1), requievi(1) |
| seg_p0067_s0001 | 0.833 | 5 (1) | 0.8374 | 5.0 | Sparguntur(1), guttae(1), omnem(2), aream(1), scuti(1) |
| seg_p0066_s0005 | 0.725 | 29 (6) | 0.7748 | 5.0 | adde(1), libet(1), Goodi(1), Jesuitae(1), narrationem(1), Henrico(2) |
| seg_p0060_s0004 | 0.714 | 25 (2) | 0.6745 | 4.0 | respondet(1), interemptionem(1), Nego(1), probat(1), ff(1), proba(2) |
| seg_p0046_s0003 | 0.706 | 12 (5) | 0.7349 | 4.0 | praemissa(1), praefatione(2), Henricum(1), Blesensem(1), Adela(1), sorore(2) |
| seg_p0066_s0003 | 0.706 | 12 (1) | 0.8295 | 5.0 | habuerit(1), eventum(1), inquisitio(1), Glastoniense(1), viderunt(2), proditum(2) |

**Read the proper-noun column.** Where a unit's rare terms are mostly capitalized (proper nouns — place/person names of the Glastonbury legend), the rarity is ONOMASTIC, a different failure mode from Zainaldin's technical-vocabulary rarity (drug names, minerals). That contrast is itself a finding: Ussher's rare-term risk is largely names, handled by the proper-noun glossary rules, not obscure common-noun terminology.
