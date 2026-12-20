# CLTK lemmatizer error on p0058 (reproducible)

Lemmatizer: CLTK LatinBackoffLemmatizer (cltk 1.5.0, lat_models_cltk). Criterion: content: norm(cltk)!=norm(gold); proper: that OR a self-return (echo=no real entry). norm = lower, strip trailing digit, ae/oe + diacritic fold, j->i, v->u.

| Category | By token | By type |
|---|---|---|
| Content words | 29/102 = 28.4% | 28/99 = 28.3% |
| Proper nouns | 13/13 = 100.0% | 12/12 = 100.0% |

Function words excluded: 55; fragments excluded: 1.

## Errors (surface -> CLTK lemma | gold)

- [C] excellentem -> `excello`  (gold `excellens`)
- [C] sapiens -> `sapio`  (gold `sapiens`)
- [C] memoriæ -> `memoriæ`  (gold `memoria`)
- [P] Anglorum -> `anglorum`  (gold `Anglus`)
- [C] annales -> `annal`  (gold `annalis`)
- [P] Johannes -> `johannes`  (gold `Johannes`)
- [P] Capgravius -> `capgravius`  (gold `Capgravius`)
- [C] vita -> `vito`  (gold `vita`)
- [P] Josephi -> `josephi`  (gold `Joseph`)
- [C] testem -> `testo`  (gold `testis`)
- [P] Melkinum -> `melkinum`  (gold `Melkinus`)
- [P] Merlinum -> `merlinum`  (gold `Merlinus`)
- [C] exemplaribus -> `exemplaris`  (gold `exemplar`)
- [P] Avallonis -> `avallonis`  (gold `Avallonia`)
- [C] cæteris -> `cæteris`  (gold `ceterus`)
- [C] sperulis -> `sperulis`  (gold `sperula`)
- [C] prophetiæ -> `prophetiæ`  (gold `prophetia`)
- [C] futurum -> `sum`  (gold `futurus`)
- [C] altissimum -> `alo`  (gold `altus`)
- [P] Abbadare -> `abbadaris`  (gold `Abbadare`)
- [C] potens -> `possum`  (gold `potens`)
- [P] Saphat -> `saphat`  (gold `Saphat`)
- [P] Joseph -> `joseph`  (gold `Joseph`)
- [P] Arimathia -> `arimathia`  (gold `Arimathia`)
- [C] jacet -> `jacet`  (gold `iaceo`)
- [C] linea -> `lineus`  (gold `linea`)
- [C] bifurcata -> `bifurcata`  (gold `bifurcatus`)
- [C] angulum -> `angulis`  (gold `angulus`)
- [C] oratorii -> `oratorius`  (gold `oratorium`)
- [C] præparatæ -> `præparatæ`  (gold `praeparatus`)
- [C] adorandam -> `adorandam`  (gold `adoro`)
- [C] supradictis -> `supradictis`  (gold `supradictus`)
- [C] sperulatis -> `sperulatis`  (gold `sperulatus`)
- [P] Joseph -> `joseph`  (gold `Joseph`)
- [C] prophetiæ -> `prophetiæ`  (gold `prophetia`)
- [P] Jesu -> `jesu`  (gold `Jesus`)
- [C] perimpleta -> `perimpleta`  (gold `perimpleo`)
- [C] sarcophagum -> `sarcophagum`  (gold `sarcophagus`)
- [C] futuris -> `sum1`  (gold `futurus`)
- [C] orbi -> `orbus`  (gold `orbis`)
- [C] ros -> `rus`  (gold `ros`)
- [C] cœli -> `cœli`  (gold `caelum`)
