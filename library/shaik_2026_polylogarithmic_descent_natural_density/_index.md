---
name: shaik_2026_polylogarithmic_descent_natural_density
title: 'Shaik (2026): polylogarithmic descent for almost all Collatz orbits in natural density'
desc: |
  Zenodo preprint, version 4.0.2, deposited on Hexagon, stating that for all
  U, R tending to infinity, natural density one of n have T^k(n) = Col^l(n)
  below (log n)^A_FP U(n), A_FP ~ 9.9911, with k and l within
  O(sqrt(log n log log n)) of (2/log(4/3)) log n and (3/log(4/3)) log n and
  both orbits below n R(n); each fixed A > A_FP has O(X/(log X)^q)
  exceptions. Statements checked against the print; proof not verified here.
tags: []
sources:
- Idris Ali Shaik, Polylogarithmic Descent for Almost All Collatz Orbits in
  Natural Density, version 4.0.2, October 4, 2026, doi:10.5281/zenodo.23132901,
  deposited as Hexagon preprint hexagon:2610.00299, version 1, 24 pages.
- Idris Ali Shaik, the same title, version 3.2.0, Zenodo, August 14, 2026,
  doi:10.5281/zenodo.21931194 (first four pages read).
license: CC-BY-4.0
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T14:39:13Z
---

# Shaik (2026): polylogarithmic descent for almost all Collatz orbits in natural density

[[_index|..]]

[[shaik_2026_polylogarithmic_descent_natural_density/corollary_1_2|corollary_1_2]]: For each fixed A > A_FP and q = kappa_* A - 1/2, all but C_A X/(log X)^q
integers n <= X have T^k(n) = Col^l(n) < (log n)^A with the centered times
of Theorem 1.1 and both orbits at most n (log n)^q; Proposition 7.1 states
the height bound alone forces that order, for the joint conclusion only.

[[shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1|theorem_1_1]]: For all U, R : N -> (0, infinity) tending to infinity, natural density one
of n have k, l with T^k(n) = Col^l(n) < (log n)^A_FP U(n),
A_FP = 1/(2 kappa_*) ~ 9.9911, k and l within K sqrt(log n log log n) of
(2/log(4/3)) log n and (3/log(4/3)) log n, and both orbits at most n R(n)
up to those times. Not an arbitrary threshold.

***

## Source and access

Idris Ali Shaik, *Polylogarithmic Descent for Almost All Collatz Orbits in
Natural Density*, version 4.0.2, dated October 4, 2026, 24 pages, with the
author's address as an independent researcher in Dubai. The copy read is the
Hexagon deposit hexagon:2610.00299, version 1 (record
https://hexagonmath.org/2610.00299v1, read 2026-11-25), deposited October 17,
2026, whose PDF (https://hexagonmath.org/pdf/2610.00299v1) prints the version
number 4.0.2, the date October 4, 2026 and the preprint DOI
10.5281/zenodo.23132901. The Hexagon record marks the text as a mix of
human-written and AI-generated text, assigns no DOI and states the license
CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); the Zenodo record of
version 4.0.2 (https://zenodo.org/records/23132901, read 2026-11-25) states
CC BY 4.0 as well, the term recorded here. The Zenodo PDF of version 4.0.2
was compared with the Hexagon copy at Theorem 1.1 and Corollary 1.2 (page 2),
which agree. Printed pages 1–24 are file pages 1–24, and every page number on
this card and its result pages refers to them.

The Zenodo concept record (doi:10.5281/zenodo.21931193; version list read
2026-11-25) holds eight versions: 3.2.0 to 3.2.4 (August 14 to 27, 2026),
4.0.0 (September 6), 4.0.1 (September 30) and 4.0.2 (October 4). The first
four pages of version 3.2.0 were read in the text layer: its Theorem 1.1 and
Corollary 1.2 already give natural-density descent to a target
C_tar (log n)^A for every fixed A > A_FP, within c log n shortcut steps for
every c > c_* and with every earlier iterate at most n^{1+β}, and at the
exponent A_FP itself only with added log-log factors. The abstract of
version 4.0.0 states the form recorded below, with the target
(log n)^{A_FP} U(n), two-sided times and the height bound n R(n). An SSRN
posting carries the same title (doi:10.2139/ssrn.7290240, whose Crossref
record was created on 2026-08-19); it was not read.

The paper's disclosure (page 20) says that OpenAI Codex assisted with
mathematical exploration, Lean formalization and manuscript preparation, and
that the author reviewed that material and takes responsibility for the
manuscript. Section 8 (page 19) states that Theorem 1.1, with the shared value,
both time estimates and both orbit bounds, is formalized in Lean 4 with
Mathlib and registered on Palomar as PALOMAR-2026-08-26-000005, version 4,
using only propext, Classical.choice and Quot.sound, with its source archived
at doi:10.5281/zenodo.23043600; it adds that the registered fixed-exponent
statements differ from Corollary 1.2 and Proposition 7.1 as printed, since
they allow a constant C in the target C(log n)^A and use the height
n(⌊log_2 n⌋ + 2)^q. The registry record of version 4
(https://palomar-registry.org/entry?id=PALOMAR-2026-08-26-000005&version=4,
read 2026-11-25 through the registry's public data) was registered on
2026-09-06; it names four theorems, the permitted axioms above, a comparator
and nanoda check, and the toolchain leanprover/lean4:v4.33.0, which the
`lean-toolchain` file of the repository
https://github.com/shaikidris/FirstPassageLinearTransport-Palomar pins at
the registered commit and on its main branch (read 2026-11-25). That release
lies outside the range that the advisory of 2026-08-02 on a Lean 4 kernel
soundness defect (https://openwall.com/lists/oss-security/2026/08/02/1)
states as affected, all Lean 4 versions up to and including v4.31.0 and
nightlies through 2026-07-27, and its release notes list the advisory's fix
(lean4 pull request 14577); the later v4.33.1 fixes further kernel soundness
issues (pull requests 14806 and 14807). The registered challenge file was read as
text; the corpus has not built, replayed or audited the development.

No file of this source is held. The CC BY 4.0 license that the Hexagon and
Zenodo records state is open, but no file is held, and the card cites the
edition it names above.

## Digest and reading status

**Read status: claims checked.** Read clause by clause on the page images of
the Hexagon copy: the abstract (page 1); the conventions, display (1.1),
Theorem 1.1, Corollary 1.2 and the remarks after them (pages 2–3); the
relation to earlier results and the outline of the main estimate, with
display (1.2) (pages 3–4); the deductions of Theorem 1.1 and Corollary 1.2
from Proposition 6.4 (page 18); Proposition 7.1 with its proof and Section 8
(page 19). The statement of Proposition 6.4 (pages 15–16), Sections 2–6 and
Appendix A were followed in the text layer to trace the argument. None of
the proofs is verified here, and no Lean was executed.

**Results.**

- [[shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1|Theorem 1.1]]
  (page 2): for all U, R : ℕ → (0, ∞) tending to infinity, a set of natural
  density one on which T^k(n) = Col^ℓ(n) < (log n)^{A_FP} U(n), with k and ℓ
  within K √(log n log log n) of c_* log n and (3/2)c_* log n and both orbits
  at most n R(n) up to those times.
- [[shaik_2026_polylogarithmic_descent_natural_density/corollary_1_2|Corollary 1.2]]
  (page 2): for each fixed A > A_FP and q = κ_* A − 1/2, at most
  C_A X/(log X)^q integers n ≤ X fail the same conclusion with target
  (log n)^A and height n(log n)^q; Proposition 7.1 (page 19) states that the
  height condition alone forces that order of exceptions.

**Maps and constants.** T is the shortcut map (n/2 for even n, (3n + 1)/2
for odd n), the corpus's T, and Col is the ordinary map, the corpus's C; log
is natural, ℕ = {1, 2, ...}, and a set S has natural density one when
#(S ∩ [1, X])/X → 1 (page 2). With H_2 the binary entropy in base two,
p_* = log_3 2, κ_* = 1 − H_2(p_*) ≈ 0.05004 and A_FP = 1/(2κ_*) ≈ 9.9911
(display (1.1)). The constant c_* = 2/log(4/3) ≈ 6.9521 is the reciprocal of
the mean logarithmic decrease of the equally weighted multipliers 1/2 and 3/2
(display (1.2), page 3), and (3/2)c_* = 3/log(4/3) ≈ 10.428 is the matching
ordinary clock: a shortcut step from an odd value costs two ordinary steps.
The exponent A_FP comes from the method: on the shell [2^M, 2^{M+1}) with a
final threshold 2^L, L ≍ log M, the count O(√(M log M)) of possible passage
times, a factor of order L for reversing a passage and a finite survival
bound O(L^{−3/2} 2^{−κ_* L}) multiply to M^{−(κ_* A − 1/2)} when
L ∼ A log_2 M (page 4), and the paper does not claim that A_FP is optimal
(page 19).

**Architecture.** Parity words of length M are exactly uniform on each
dyadic shell (Proposition 2.2, page 5), and an exact affine formula separates
each iterate into a multiplicative term and a correction (Proposition 2.3).
Large deviations of parity prefixes (Lemma 3.1) keep the orbit near its
drift within a block. A first passage to a lower dyadic threshold is reversed
to count the starting values that reach a given set (Proposition 4.3,
page 9), and the passages through decreasing thresholds are first passages
of the original orbit (Lemma 5.1, page 10), so later failures are counted
among the starting values themselves, without assuming that the values
reached are uniformly distributed. Only O(√(M log M)) cumulative passage
times can occur at each threshold (Lemma 6.1, page 11), and near the final
rank a ballot-type estimate for fair binary words (Lemma A.3, page 21) bounds
the blocks that fail to cross. Proposition 6.4 (page 15) combines these into a
shell estimate with exceptional proportion
C(√((M + 2) log(M + 2)/(L + 1)) 2^{−κ_* L} + (M + 2)^{−N} + R_M^{−1}), and
the paper derives Theorem 1.1 and Corollary 1.2 by choosing L and R_M on each
shell (page 18). The argument counts parity words and uses no Fourier estimate
and no irrationality measure.

**Limits.** The target is polylogarithmic: the paper reaches neither a fixed
multiple of (log n)^{A_FP} (page 2) nor an arbitrary threshold tending to
infinity, which it says it does not claim (page 3). The constants K, n_0,
C_A, K_A and n_A are not given numerically. The times k and ℓ are
constructed witnesses, not first times below the target (page 15). Every
conclusion is a density-one statement; none concerns a single orbit, and none
controls an orbit after its witness. Proposition 7.1 bounds the exceptions
from below only for the joint conclusion with its height bound, not for
descent alone (page 19).

**Relation to other sources.** The paper (page 3) cites Korec's descent below
n^θ for each θ > log 3/log 4, Inselmann's descent below every fixed power
n^ε, [[tao_2019_almost_all_orbits/_index|Tao's theorem]] in logarithmic
density, and the preprints of
[[allikvere_2026_almost_bounded_natural_density/_index|Allikvere]], in its
version 2 (reference 14, page 24), and
[[mazur_2026_natural_density_log_time/_index|Mazur]] as stating descent below
every diverging threshold in natural density, with ordinary times eventually
below 12 log n and 436 log n. Against
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]],
which reaches every threshold f(N) tending to infinity within
C_Coll log N < 436 log N ordinary steps, and
[[allikvere_2026_almost_bounded_natural_density/corollary_1_4|Allikvere's
Corollary 1.4]], which does so within
(3/ln(4/3) + 1/ln 2) ln N + O((ln N)^{0.8}) ordinary steps, below 12 ln N
for large N, Theorem 1.1 here reaches only the polylogarithmic targets, but
within ordinary time (3/log(4/3)) log n + O(√(log n log log n)), shorter
than both clocks, at a value shared with the shortcut orbit and under a
prescribed relative height; neither of those theorems implies Theorem 1.1
here, and it implies neither. The paper notes that Mazur's Theorem 1.2 and
[[allikvere_2026_almost_bounded_natural_density/theorem_1_3|Allikvere's
Theorem 1.3]], fixed-target rates, bound a different event, failure to reach
a fixed N_0 (page 3). It says that its proof is independent of the author's
earlier endpoint-transport preprint on a stretched-logarithmic target
(page 3). The
same author's [[shaik_2026_positive_density_every_rate/_index|positive-density
paper]] cites this paper as its reference 7, as a comparison and not as an
input to its proof (page 4 of that paper).

**Bearing on the corpus.** No corpus page consumes the paper, and its hooks
are prospective. Its ordinary clock 3/log(4/3) ≈ 10.428 per log n is the
threshold c_0 of
[[shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's Theorem I.1]]:
Theorem 1.1 states that almost every start reaches a polylogarithmic value
within (c_0 + o(1)) log n ordinary steps, while Theorem I.1 has a positive
proportion of starts reach 1 within c log n steps for each c > c_0. Like
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]], it
concerns a moving threshold, so it does not reach the constant-threshold bad
set of
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|L9's
density-zero door]].
