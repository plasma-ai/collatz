---
name: garcia_tal_1999_dossier
title: "Garcia–Tal (1999): A note on the generalized 3n+1 problem"
desc: |
  The primary source behind the FLOOR import: Garcia-Tal (1999), the
  published collision-free-transversal density theorem for generalized 3n+1
  maps, held as the journal PDF.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-08-05T20:24:33Z
updated: 2026-10-07T19:28:52Z
---

# Garcia–Tal (1999): A note on the generalized 3n+1 problem

[[_index|..]]

[[garcia_tal_1999_dossier/official.pdf|official.pdf]]: ...

***

## Source and access

M. V. P. Garcia and F. A. Tal, *A note on the generalized 3n+1 problem*, Acta
Arith. 90 (1999) 245–250, DOI 10.4064/aa-90-3-245-250. Six pages, A4, PDF 1.2
(the journal digitization, dvipdfm production). Held as
[official.pdf](official.pdf): 211,308 bytes. IMPAN's
article page offers the PDF "Free download under CC-BY license", no version
named (https://doi.org/10.4064/aa-90-3-245-250, read 2026-10-02). The holding
keeps the filename it was filed under rather than `author_year_slug` naming,
and the import record and L683's provenance section cite it by that name. The
PDF is the only canonical holding; text and page-image conversions are
regenerated from it on demand.

## Digest and reading status

Proves the collision-free-transversal density theorem (Theorem 1, p. 249: the
Banach density of a complete transversal is zero) for the Hasse-map family
with parameters `(M, d)` (the print writes `m`): integers `M > d >= 2` with
`gcd(M, d) = 1` and `M < d^{d/(d-1)}`, `R_d` a complete system of non-zero
residues modulo `d`, and `H(x) = x/d` when `d` divides `x`, otherwise
`H(x) = (Mx − φ(Mx))/d` with `φ(Mx)` the residue of `Mx` in `R_d`.
Synchronized collision equivalence partitions the positive integers, and
every complete transversal `P` meets every window of length `k` in at most
`2(⌊log_d k⌋+1)(k^{1−δ1} + g(k))` points with `g(k) = O(k^{δ2})`, the
constants map-level — the window-uniform power-saving bound GT(6) (display
(6), p. 249). At `(M, d) = (3, 2)` with `R_2 = {0, −1}` the map is exactly the
shortcut `T`. Consumed by
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]],
which composes GT(6) with the collision-freedom embedding (an infinite orbit's
values are pairwise non-equivalent, so the orbit embeds whole in a complete
transversal) and exact dyadic summation into FLOOR — the statement of
[[../wiki/theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0): every
divergent positive shortcut orbit has convergent reciprocal sum. The paper's
imported census input (Proposition 1, p. 248, Heppner's exceptional drop
census, DOI 10.1007/BF01226454) is not load-bearing as an unread constant: the
import record's evidence holds an independent classical-case re-derivation
with explicit `(δ1, δ2) = (1/20, 199/200)`.

Read status: proof verified — the consumed statement is GT(6), the
window-uniform bound Theorem 1's proof supplies, at `(M, d) = (3, 2)` only,
together with its supporting Lemmas 1–2 (p. 247) and Fundamental Lemma 3
(p. 248). The proof is kernel-checked in
`lean/Collatz/SpinePotential/L683_GarciaTalFloor/`: `O3dFundamental.lean`
formalizes Lemma 1, Lemma 2 and Fundamental Lemma 3 against the paper's lines
with two proof-text repairs made explicit (the anchor `z` may be zero;
translated residuals keep their witnesses in the original window),
`CensusCore.lean`/`CensusAssembly.lean` replace the Heppner Proposition 1 input
with an in-tree census, `Dyadic.lean` proves `GT6Dyadic` (`cvg_gt6Dyadic`) with
explicit constants, and `Proof.lean` closes `Collatz.L683.claim` on the standard
axiom trio. The line-by-line read of the source is of Fundamental Lemma 3's
proof (pp. 248–249) and Theorem 1's hypothesis walk (p. 249), carried in the
kernel files' own line-referenced comments; the whole-statement fidelity audit
of L683's statement (not of the paper's lemmas) is adopted at
`spine_potential/L683_garcia_tal_floor/evidence/verify/fidelity_report.md`
(fidelity-confirmed, ungraded, warranting no tier). The paper's general-parameter theorem and its
Proposition 1 census are not verified here; only the specialization the corpus
consumes is.

Disclosure: on 2026-10-07 the digest's statement of the Hasse-map family was
completed with the print's standing hypotheses (`M > d >= 2`,
`gcd(M, d) = 1`, a complete system of non-zero residues `R_d`) and its
classical specialization was given its residue system `R_2 = {0, −1}`; the
consumed bound GT(6) at `(3, 2)` is unchanged.
