---
name: library/garcia_tal_1999_dossier
desc: |
  The primary source behind the FLOOR import: Garcia-Tal (1999), the
  published collision-free-transversal density theorem for generalized 3n+1
  maps, held as the journal PDF the GT-FLOOR adjudication read.
tags: []
sources: []
created: 2026-08-05T20:24:33Z
updated: 2026-09-17T00:52:45Z
---

# library/garcia_tal_1999_dossier

[[library/_index|..]]

[[library/garcia_tal_1999_dossier/official.pdf|official.pdf]]: ...

***

This source folder holds the journal PDF under the filename the GT-FLOOR
adjudication gave it, `official.pdf`, rather than `author_year_slug`
naming. The adjudication worked from a thirteen-payload dossier: this PDF
under two names, text and page-image conversions of it (source_numbered.txt,
source.txt, page-4.png, page-5.png), its audit worksheets (audit.py,
audit_output.txt, AUDIT.md, FORMULATION.md, source_compare.txt,
source_info.txt) and a fetch trace (heppner_fetch_headers.txt), all listed in
a byte manifest. Only the PDF is canonical, and the repository holds a
source's bytes once, under one SHA-256 line on its card, so this folder holds
the PDF as `official.pdf` alone, with no second copy and no manifest; the
held file is the whole custody. The conversions are regenerated from it on
demand; the worksheets' mathematical content is consumed whole on the import
record and in L683's verification home; the fetch trace's provenance facts
are carried on this card. The adjudication's own check that all thirteen
payloads matched its manifest is a fact of that adjudication and is not
reproducible from this folder.

## Card catalog

### official.pdf

M. V. P. Garcia and F. A. Tal, *A note on the generalized 3n+1
problem*, Acta Arith. 90 (1999) 245-250, DOI 10.4064/aa-90-3-245-250.
Six pages, A4, PDF 1.2 (the journal digitization, dvipdfm production).
Held as [official.pdf](official.pdf): 211,308 bytes, SHA-256
`dc2ab0a006bdc25430cd14f578439937b37eda3cda0701688be12e49d5c51dd8`.
The import record and L683's provenance section cite this holding.
Proves the collision-free-transversal density theorem for the Hasse-map
family with parameters `(M, d)`, `M < d^{d/(d-1)}`: synchronized
collision equivalence partitions the positive integers, and every
complete transversal `P` meets every window of length `k` in at most
`2(⌊log_d k⌋+1)(k^{1−δ1} + g(k))` points with `g(k) = O(k^{δ2})`, the
constants map-level — the window-uniform power-saving bound GT(6). At
`(M, d) = (3, 2)` the map is exactly the shortcut `T`. Consumed by
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]],
which composes GT(6) with the collision-freedom embedding (an infinite
orbit's values are pairwise non-equivalent, so the orbit embeds whole in
a complete transversal) and exact dyadic summation into FLOOR — the
statement of [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
(tier 2): every divergent positive shortcut orbit has convergent
reciprocal sum. The paper's imported census input (Proposition 1,
Heppner's exceptional drop census, DOI 10.1007/BF01226454) is not
load-bearing as an unread constant: the import record's evidence holds
an independent classical-case re-derivation with explicit
`(δ1, δ2) = (1/20, 199/200)`.

Read status: proof verified — the consumed statement is GT(6), the window-uniform bound Theorem 1's proof supplies, at `(M, d) = (3, 2)` only, together with its supporting Lemmas 1–2 and Fundamental Lemma 3. The proof is kernel-checked in `lean/Collatz/SpinePotential/L683_GarciaTalFloor/`: `O3dFundamental.lean` formalizes Lemma 1, Lemma 2 and Fundamental Lemma 3 against the paper's lines with two proof-text repairs made explicit (the anchor `z` may be zero; translated residuals keep their witnesses in the original window), `CensusCore.lean`/`CensusAssembly.lean` replace the Heppner Proposition 1 input with an in-tree census, `Dyadic.lean` proves `GT6Dyadic` (`cvg_gt6Dyadic`) with explicit constants, and `Proof.lean` closes `Collatz.L683.claim` on the standard axiom trio. The line-by-line read of the source is of Fundamental Lemma 3's proof (source lines 153–178) and Theorem 1's hypothesis walk, carried in the kernel files' own line-referenced comments; the whole-statement fidelity audit is adopted at `spine_potential/L683_garcia_tal_floor/evidence/verify/fidelity_report.md` (fidelity-confirmed). The paper's general-parameter theorem and its Proposition 1 census are not verified here; only the specialization the corpus consumes is.
