---
name: mazur_2026_positive_density_log_time
title: 'Mazur (2026): positive-density convergence in logarithmic time'
desc: |
  Version 2 reports an explicit positive lower natural density of starts
  reaching 1 in at most 10.46 log n ordinary Collatz steps, with a companion
  Lean package. Statements checked; source proof standing is recorded separately.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, September 5, 2026, ProofAtlas, 13 pages.
license: reserved
created: 2026-09-06T22:00:00Z
updated: 2026-11-25T08:15:44Z
---

# Mazur (2026): positive-density convergence in logarithmic time

[[_index|..]]

[[mazur_2026_positive_density_log_time/corollary_1_2|corollary_1_2]]: The same explicit density constant and cutoff work with the weaker time
coefficient 262/25 = 10.48. This is the version 2 corollary, not its sharper
main theorem.

[[mazur_2026_positive_density_log_time/formalization|formalization]]: Public Lean statement, pinned source provenance, and the native L715
correspondence, with external checking and corpus fidelity kept distinct.

[[mazur_2026_positive_density_log_time/lemma_6_1|lemma_6_1]]: For the selected terminal histories, X U_(n,X) <= M times the number of
distinct sources, all lying in [X,32X). Histories are retained until
multiplicity and per-source charge have been controlled.

[[mazur_2026_positive_density_log_time/lemma_7_3|lemma_7_3]]: For the source's central and terminal restricted histories, all odd steps
and all divisions by two, including the final seed-to-1 step, total at most
(523/50) log x ordinary steps.

[[mazur_2026_positive_density_log_time/proposition_4_2|proposition_4_2]]: A seed-uniform variation bound and finite ternary averaging select one
positive odd unit M with S(M) = 1 and positive limiting central-history
mark. The seed is fixed before the counting cutoff varies.

[[mazur_2026_positive_density_log_time/proposition_5_3|proposition_5_3]]: A comparison of fixed coarse and growing ternary moduli turns positive
residue-weighted terminal mass into positive history mass while retaining
central and terminal-depth predicates in the useful term.

[[mazur_2026_positive_density_log_time/section_8|section_8]]: The finite arithmetic definitions behind Theorem 1.1, including the
mixing coefficient, bounded seed, fixed modulus, and all-history cutoff.
Explicit does not mean practically evaluable; the definitions are checked.

[[mazur_2026_positive_density_log_time/theorem_1_1|theorem_1_1]]: For fixed explicit c > 0 and X0, every integer X >= X0 has at least cX
positive starts n < X reaching 1 within (523/50) log n ordinary steps.
Version 2 statement checked; the native L715 claim records adaptation standing.

***

Lech Mazur, *Explicit Positive-Density Collatz Convergence in Logarithmic Time*,
version 2, September 5, 2026, 13 pages. The canonical inspected text is the
[version 2 PDF](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).
The file that URL served on 2026-09-21 is a later revision, whose first page
prints "Date: September 6, 2026; version 2.1": the same title and author, 13
pages, and an abstract stating the same 523/50 time constant. The copy read was
`mazur_2026_positive_density_log_time_v2_1.pdf` (186,494 bytes). No notice is
printed; the publisher's formalization page states that the paper has hosting
permission with no general open-content license
(https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/,
read 2026-10-02), so every other right is reserved; the Apache-2.0 term there
covers the Lean source only, which this card does not hold. The version 2 bytes
that were read are not held; the extracted statements below are read against
version 2.1 (the "Version 2.1 read" paragraph below). The accompanying
[version 2 artifact
page](https://www.proofatlas.ai/proofs/artifact.collatz.positive_density_log_time.lean-package.v002.html)
identifies the formal source and its supplied evidence: the public source is
release commit `0aef8b0cfaaf6959500063472f2e328c60df8d54`, whose public module
`CollatzPositiveDensity.lean` is the inspected upstream statement file. The
publisher's [formalization page](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/),
read on 2026-11-25, names a later reduced source instead, which
[[mazur_2026_positive_density_log_time/formalization|the formalization page of this card]]
records and which was not compared with that release. This
paper is different from the same author's
[[mazur_2026_natural_density_log_time/_index|natural-density
almost-bounded orbits in logarithmic time]] (27 pages, version 2 of July 21,
2026), which concerns descent below a growing threshold rather than arrival
at 1.

**Read status: claims checked.** The extracted statements of Theorem 1.1,
Corollary 1.2, Proposition 4.2, Proposition 5.3, Lemma 6.1, and Lemma 7.3,
their relevant definitions, and the Section 8 constant recipe were read against
the primary text. The proof discussion below is a digest of the author's
argument, not an independent proof verification. In particular, the numerical
Fourier and renewal estimates behind Lemma 8.1 are summarized in the paper and
developed in the companion Lean source. The separate
[[mazur_2026_positive_density_log_time/formalization|formalization record]]
describes the selected native source, its proof-script and comment adaptations,
and what executable checks warrant. The native
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 claim]]
records Theorem 1.1 and its same-constant 10.48 consequence under the corpus's
ordinary map. Its tier belongs to that adaptation; the library's read status
does not become an independent proof verification merely because Lean code is
available.

**Version 2.1 read.** The version 2.1 file was read in full
against every statement this card, its result pages, the native
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 claim]]
and its fidelity record attribute to version 2; the statement-by-statement
table is retained as
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/mazur_v2_1_comparison|the version 2.1 comparison page]]
beside that record, an author reading that changes no standing. Unchanged:
Theorem 1.1 (page 1: the ordinary map (1.1), τ(n) with τ(1) = 0, the natural
logarithm, and at least cX starts 1 ≤ n < X with τ(n) ≤ (523/50) log n for
every integer X ≥ X0, with c and X0 from Section 8); Corollary 1.2 (page 1:
262/25 = 10.48 with the same c and X0, from log n ≥ 0 and 523/50 < 262/25);
Proposition 4.2 (page 5: b_0 ≥ 32^5, an odd M ≥ 16^{b_0} with 3 ∤ M,
S(M) = 1 and z(M) > 0); Proposition 5.3 (page 7: display (5.4) with the
factor (8/9) 3^m and the error 44 P C_2/m², and η = 9a/(16 · 3^m) in (5.5));
Lemma 6.1 (page 8, display (6.1): X U_{n,X} ≤ P #S_{n,X} with
S_{n,X} ⊂ [X, 32X)); Lemma 7.3 (pages 8–10: τ(x) ≤ (523/50) log x, with
b_0 = 512^5, κ = 34881/10000 in (7.7) and κ(L + h) + 1 ≤ (523/50) L in
(7.9)); every constant of the Section 8 recipe (pages 10–11, displays
(8.1)–(8.6), Lemma 8.1's 2C/(3m^6), the caps K_j = 16 + ⌊j/100⌋ and the
height recurrence E(j + 1) = E(j) + 17 + ⌊j/100⌋ + t(β(j))); the mass
175/256 ≥ 2/3 of (8.8), the height bound (8.9), U_{n,X} ≥ 3/(8 · 2^m) in
(8.10), and the proof of Theorem 1.1 assembled on page 13. Moved: nothing
the records locate by page sits on another page in 2.1 (Lemma 6.1 is on
page 8; the range 7–8 above covers the U_{n,X} definition on page 7).
Changed: no recorded statement, constant, hypothesis or page differs. The
first page prints the date line "September 6, 2026; version 2.1" and a
generative-AI disclosure paragraph; the version 2 text is not held, so
differences between the two versions outside the recorded statements cannot
be listed. No discrepancy for review.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Result and limits

[[mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]] gives
explicit constants with a linear lower count of starts reaching **1**, together
with an ordinary-time bound. This is a positive **lower natural density** result,
not merely logarithmic density or descent below a growing target. It asserts
neither density one nor existence of the natural density. Its explicit constants
are extremely small and large, respectively; the paper claims no practical
numerical range.
[[lau_2026_explicit_positive_lower_density/appendix_b|Lau's Appendix B]] (claims
checked; the inequalities read, not recomputed) puts both X0 and 1/c below a
tower of seven 2s topped by 173. Later preprints (each claims checked; proof not
verified) keep the construction and claim better constants:
[[lau_2026_explicit_positive_lower_density/corollary_1_2|Lau's Corollary 1.2]]
the density 1/D_A, D_A = 2^(2^(2^163)), at the clock 10.46, and
[[shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's Theorem I.1]] every
clock above 3/log(4/3), with one constant for all of them. The Collatz
conjecture remains unresolved.

The theorem strengthens the target-1 sublinear counting conclusion of
[[krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov-Lagarias
Theorem 6.1]]. That earlier theorem also concerns other positive targets not
divisible by three; Mazur's theorem here does **not** supply a positive-density
conclusion for every such target. Existing uses of the general-target theorem
therefore cannot be replaced merely by substituting the new linear bound.
The same author's later
[[mazur_2026_positive_lower_density_predecessors/_index|predecessor-density
note]] claims that conclusion separately, from this paper's estimates taken
before the seed is specialized to reach 1; it gives no time bound, and its
constants depend on the target and are not effective.
The paper also distinguishes Tao's almost-bounded conclusion, whose allowed
target tends to infinity, from reaching the fixed target 1.

## Proof architecture

The construction builds actual integral odd inverse orbits and preserves their
complete valuation histories. It weights a word of length `d` and valuation
sum `A` by `3^d 2^(-A)`; reference geometric probabilities and ternary residue
densities are auxiliary objects, not assertions about independent valuations
along an individual integer orbit.

1. Finite ternary mixing and transfer estimates control central-history marks
   with a tail bound uniform in the seed. Finite residue averaging then selects
   [[mazur_2026_positive_density_log_time/proposition_4_2|one convergent
   seed with positive limiting mass]], fixed before the counting cutoff varies.
2. A terminal depth restriction selects short histories. The
   [[mazur_2026_positive_density_log_time/proposition_5_3|two-modulus
   comparison]] removes the residue density while retaining both selection
   predicates in the useful mass.
3. [[mazur_2026_positive_density_log_time/lemma_6_1|Source charge]]
   converts weighted histories to distinct integer counts. Overlap of the
   admissible scale intervals gives every sufficiently large cutoff, rather than
   a sparse sequence of scales.
4. [[mazur_2026_positive_density_log_time/lemma_7_3|The complete valuation
   sum]] includes the final seed-to-1 step and yields the ordinary-time constant.
   [[mazur_2026_positive_density_log_time/section_8|Section 8]] replaces
   qualitative constants and eventual thresholds with a finite arithmetic recipe.

The reusable interfaces are the uniform fixed-seed argument, preservation of
the selected histories through unweighting and counting, and the conversion
from odd-orbit depth to ordinary time. Applying any of them outside the supplied
construction needs its hypotheses checked; positive density of this convergent
set alone gives no conclusion about a particular hypothetical divergent orbit.
