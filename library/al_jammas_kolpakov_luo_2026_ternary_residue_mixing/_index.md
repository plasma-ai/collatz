---
name: al_jammas_kolpakov_luo_2026_ternary_residue_mixing
title: 'Al-Jammas, Kolpakov and Luo (2026): ternary residue mixing and natural density descent for the Collatz map'
desc: |
  HAL preprint, version 1, stating that the N whose Collatz orbit stays above
  2M have upper natural density at most C_A (log M)^(-A) + C_A M^(-c') for
  every A > 0, so for every f tending to infinity orbmin(N) < f(N) on a set
  of natural density one; no time bound. Ternary Fourier decay comes from
  pairing 2-adic valuations into exact cosine factors. Statements checked
  against the print; proof not verified here.
tags: []
sources:
- Humam al-Jammas, Alexander Kolpakov, Luo Yi Den, Ternary Residue Mixing
  and Natural Density Descent for the Collatz Map, HAL preprint
  hal-05716421, version 1, August 2026, 34 pages.
- The same title, SSRN, doi:10.2139/ssrn.7434138 (not read).
license: CC-BY-4.0
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T14:39:13Z
---

# Al-Jammas, Kolpakov and Luo (2026): ternary residue mixing and natural density descent for the Collatz map

[[_index|..]]

[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2|corollary_1_2]]: For every f : N -> (0, infinity) with f(N) -> infinity, the N with
orbmin(N) < f(N) have natural density one, hence logarithmic density one:
Tao's Theorem 1.3 in natural density, with no time bound. Mazur's
natural-density theorem states the same conclusion with a clock.

[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|theorem_1_1]]: There is an absolute c' > 0 such that for every A > 0 the N with
orbmin(N) > 2M have upper natural density at most
C_A (log M)^(-A) + C_A M^(-c') for all sufficiently large M: for the fixed
threshold N_0 = 2M, faster than every power of 1/log N_0. Untimed; the
constants are existential.

***

## Source and access

Humam al-Jammas, Alexander Kolpakov and Luo Yi Den, *Ternary Residue Mixing
and Natural Density Descent for the Collatz Map*, dated August 2026, 34
pages, the byline's order and spelling. The HAL record lists the authors as
Humam Al-Jammas, Alexander Kolpakov and Yi Den Luo with the affiliation The
University of Austin (UATX), and the Crossref record of the SSRN posting
lists Yi Den Luo, Alexander Kolpakov and Humam al-Jammas. The copy read is
the HAL file of hal-05716421, version 1
(https://hal.science/hal-05716421v1, file
https://hal.science/hal-05716421/file/collatz_novikov_paths.pdf). Its first
page is HAL's cover sheet, which states distribution under CC BY 4.0, so
printed pages 1–34 are file pages 2–35; every page number on this card and
its result pages is a printed one. The HAL record, read through HAL's public
API on 2026-11-25, gives the submission date 2026-08-13, the date the deposit
was made public, 2026-09-17, and the license CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/), the term recorded here. The
SSRN posting (doi:10.2139/ssrn.7434138) has a Crossref record created on
2026-09-15 (read 2026-11-25) whose abstract matches the paper's; the SSRN
page itself could not be read.

Section 9 (pages 33–34) describes a companion Lean development that takes
the phase estimate, the mixing theorem, the comparison with integer blocks,
the branching construction of Section 7 and the link between the ordinary
and Syracuse orbits as assumptions, checks finite identities and the
elementary density arguments, and derives the density conclusion from those
assumptions; by the paper's own account it is not an unconditional Lean
proof of Theorem 1.1. The paper refers to a file formal/README.md but
prints no address for the development, the corpus did not locate it, and
its Lean toolchain is not known here.

No file of this source is held. The CC BY 4.0 license that the HAL record
and the cover sheet state is open, but no file is held, and the card cites
the edition it names above.

## Digest and reading status

**Read status: claims checked.** Read clause by clause on the page images of
the HAL file: the abstract (page 1); the definitions of Col, orbmin and upper
natural density, Theorem 1.1 and the remark after it (page 2); Corollary 1.2
with its proof, display (2) and the outline of the proof (pages 3–4);
Theorem 8.1 with its proof (page 32); the proof of Theorem 1.1 and Section 9
(pages 33–34). The definitions of Section 2, display (7), Proposition 3.2,
Theorems 4.10, 4.11, 5.2, 6.2, 7.1 and 7.4 and Lemma 7.3 were read in the
text layer, for the architecture only; the proofs of Sections 3–7 were not
read, and no proof is verified here.

**Results.**

- [[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|Theorem 1.1]]
  (page 2): there is an absolute c′ > 0 such that for every A > 0 the set of
  N with orbmin(N) > 2M has upper natural density at most
  C_A (log M)^{−A} + C_A M^{−c′} for all sufficiently large M.
- [[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2|Corollary 1.2]]
  (page 3): for every f : ℕ → (0, ∞) tending to infinity,
  {N : orbmin(N) < f(N)} has natural density one, and so logarithmic
  density one.

**Maps and conventions.** Col is the ordinary map (3N + 1 for odd N, N/2 for
even N), the corpus's C, and orbmin(N) = min_{j≥0} Col^j(N), the start
included (page 2). The upper natural density is
d̄(E) = limsup_{X→∞} #(E ∩ [1, X])/X, and d(E) is the limit where it exists.
The threshold in Theorem 1.1 is 2M, twice M, and the paper says the factor 2
only eases the passage from odd integers to all integers (page 2); log is
natural (page 4). The proof works with the Syracuse map
Syr(N) = (3N + 1)/2^{ν_2(3N+1)} on odd N (display (2), page 3).

**Architecture.** The introduction (pages 3–4) gives four parts. First,
consecutive 2-adic valuations of the Syracuse map are grouped in pairs;
averaging over the two orders of a pair gives an exact cosine factor, and
the absolute values bound each primitive Fourier coefficient of the law μ_n
of the offset X_n = Σ_{j<n} 3^j 2^{−S_{j+1}} mod 3^n (display (7), page 6) by
an expected product of such factors (Proposition 3.2, page 8). A phase that
stays near zero forces a long divisibility by powers of 2; at the crossing
the number of completed pairs is binomial and nearly uniform modulo a power
of 2, and a short new block samples the powers of 9 modulo a power of 2, which
forces an average loss. The paper derives from this
sup |μ̂_n(ξ)| ≤ C_A n^{−A} over primitive ξ for every A > 0 (Theorem 4.11,
page 19), a bound of the strength of
[[tao_2019_almost_all_orbits/proposition_1_17|Tao's Proposition 1.17]] for
the same offset with its word reversed. Second, an ℓ¹ mixing theorem between
two ternary conductors keeps the valuation sum of a block as a label on a
subprobability measure instead of conditioning on it (Theorem 5.2,
page 21). Third, exact affine identities for valuation words and the Chinese
remainder theorem transfer the residue statement to odd integers in long
intervals (Theorem 6.2, page 25). Fourth, blocks of prescribed length, each
lowering the logarithm of the interval size by a factor in a fixed interval
below one, are iterated across scales with only the current and preceding
valuation sums retained, and a tree bound for weighted errors (Lemma 7.3,
page 31) sums the errors over all scales: Theorem 7.4 (page 31) bounds by
C_A (log M)^{−A} + C_A M^{−c′} the probability that a uniform odd integer in
(Y, 2Y], for any Y ≥ M, has no Syracuse iterate at most 2M. Theorem 8.1
(page 32) turns this into the bound for odd integers, and the odd part of N
gives Theorem 1.1 (page 33). The paper's references are Everett,
Lagarias–Weiss, Tao and Terras, and it cites no irrationality measure for
log_2 3.

**Limits.** The paper states no time bound: its blocks argue descent at a
selected block endpoint, and it says that it neither identifies the first
crossing of a level nor estimates its time (page 4). The constants c′ and
C_A and the range of M are existential, so the theorem gives no finite-range
estimate, and the rate holds for the upper density, a limit in X, not at
each finite X. Descent below a growing threshold is not arrival at 1, and no
statement concerns a single orbit.

**Relation to other sources.** The paper compares Theorem 1.1 only with
[[tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3]]; Corollary 1.2
implies it, since natural density one implies logarithmic density one and a
positive f costs nothing (a divergent f is positive from some point on, and
finitely many starts do not change a density). It does not cite
[[mazur_2026_natural_density_log_time/_index|Mazur's natural-density paper]]
(version 2, July 21, 2026) or
[[allikvere_2026_almost_bounded_natural_density/_index|Allikvere's Zenodo
preprint]] (version 1, July 13, 2026), whose
[[allikvere_2026_almost_bounded_natural_density/theorem_1_2|Theorem 1.2]]
states the same qualitative conclusion.
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's
Theorem 1.1]] (ii) states Corollary 1.2's conclusion within C_Coll log N
ordinary steps, C_Coll < 436, so the qualitative conclusion is not new
there. The rate differs:
[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]]
bounds the odd N ≤ x whose Syracuse orbit takes no value at most N_0 within
C_Syr log N steps by C_d (log N_0)^{−d} x for every x ≥ 2, for each
0 < d < 5/143. That event contains the event of Theorem 8.1 here at
N_0 = 2M, an orbit that never comes down to 2M, so on this untimed event the
bound here, faster than every power of 1/log N_0, is the stronger one, while
Mazur's also holds at each finite x and with a clock. Neither paper's
results imply the other's. Allikvere's version 2 (July 22, 2026) adds
[[allikvere_2026_almost_bounded_natural_density/corollary_1_4|Corollary
1.4]], a witness within fewer than 12 ln N ordinary steps for large N,
which implies Corollary 1.2 here, and
[[allikvere_2026_almost_bounded_natural_density/theorem_1_3|Theorem 1.3]],
which bounds the timed event of a shorter Syracuse clock by
C_0((log N_0)^{−1/29} + x^{−1/2000}) x; that event too contains the event of
Theorem 8.1 at N_0 = 2M, and Theorem 1.3 and Theorem 8.1 compare as Mazur's
Theorem 1.2 does, neither implying the other.

**Bearing on the corpus.** No corpus page consumes the paper, and its hooks
are prospective. Like
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]], its
conclusion concerns thresholds tending to infinity, so it does not reach the
constant-threshold bad set of
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|L9's
density-zero door]].
[[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434
imports the 3-adic character-sum decay as a cited input pinned at Tao's
Proposition 1.17]]; Theorem 4.11 here states a decay bound of that strength
for the same offset law, argued by another method, pairing, and is a possible
second source for that import that no corpus page uses.
