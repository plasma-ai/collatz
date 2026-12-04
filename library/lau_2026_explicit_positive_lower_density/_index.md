---
name: lau_2026_explicit_positive_lower_density
title: 'Lau (2026): explicit positive lower density for the Collatz conjecture'
desc: |
  Hexagon preprint, version 2, stating that for every N at least
  floor(N/D_A) odd n < N reach 1 within floor(10.46 log n) ordinary steps,
  D_A = 2^(2^(2^163)), and that every target t with 3 not dividing t gets the
  effective constant t^(-25/11)/D_A; Appendix B bounds Mazur's constants by a
  seven-fold tower. The paper says AxiomProver produced and formalized its
  mathematics in Lean. Statements checked against the print. A local Lean
  build checked the formal statement of Theorem 1.3, and two readings of the
  written proof are on record; the proof is not otherwise verified here.
tags: []
sources:
- Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
  Hexagon preprint hexagon:2610.00249, version 2, October 21, 2026, 71 pages.
license: CC-BY-4.0
created: 2026-11-02T19:52:09Z
updated: 2026-12-04T02:17:36Z
---

# Lau (2026): explicit positive lower density for the Collatz conjecture

[[_index|..]]

[[lau_2026_explicit_positive_lower_density/appendix_b|appendix_b]]: From the arithmetic definitions of Mazur's Section 8, his density constant
and cutoff satisfy 1/c_M < D_M and X_M < D_M, D_M a tower of seven 2s topped
by 173, so his Theorem 1.1 holds with cutoff D_M and density 1/D_M.

[[lau_2026_explicit_positive_lower_density/corollary_1_2|corollary_1_2]]: For every N, at least floor(N/D_A) odd n < N, D_A = 2^(2^(2^163)), reach 1
within floor(10.46 log n) ordinary steps and floor(3.4881 log n) Syracuse
steps: Mazur's clock with a three-fold tower for the density constant.

[[lau_2026_explicit_positive_lower_density/corollary_1_6|corollary_1_6]]: If the starts n <= X that reach 1 have density tending to one, every
positive integer reaches 1: a failing start would pass a value t with
3 not dividing t, whose predecessors have positive density by Theorem 1.3.

[[lau_2026_explicit_positive_lower_density/lau_2026_explicit_positive_lower_density.pdf|lau_2026_explicit_positive_lower_density.pdf]]: ...

[[lau_2026_explicit_positive_lower_density/theorem_1_3|theorem_1_3]]: For every positive t with 3 not dividing t and every N, at least
floor(t^(-25/11) N/D_A) odd n < N reach t within floor(10.46 log(n/t))
ordinary steps; the seed is chosen without deciding whether t lies on a
cycle, so the constant is effective, cycle members included.

***

## Source and access

Kenny Lau, *Explicit positive lower density for the Collatz Conjecture*,
Hexagon preprint hexagon:2610.00249, version 2, 71 pages, with the author's
address at Axiom Math. The Hexagon record
(https://hexagonmath.org/2610.00249v2, read 2026-11-02) lists version 1,
deposited October 14, 2026 and superseded, and version 2, deposited
October 21, 2026; it assigns no DOI, links the Palomar formalization record
PALOMAR-2026-10-15-000013, and states the license CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/), the term recorded here. The
PDF itself prints no license notice. The held file is the version 2 PDF
fetched from https://hexagonmath.org/pdf/2610.00249v2,
[lau_2026_explicit_positive_lower_density.pdf](lau_2026_explicit_positive_lower_density.pdf),
with its transcription beside it, a conversion of the PDF's text layer that
flattens stacked exponents, D_A and D_M among them; the PDF governs wherever
the two differ. Only the first page of version 1
(https://hexagonmath.org/pdf/2610.00249v1, 70 pages) was read, for
comparison: its Corollary 1.2 takes the cutoff 2^(D) and the density 1/D with
D = 2^(2^(2^87640)), and its Theorem 1.3 the cutoff 2^(t^3 D) and the constant
t^(−4)/D, both with the same clocks. Version 2 replaces these with the
cutoff-free forms below, whose density constant is far larger; the record
gives no reason, and the two proofs were not compared. File pages 1–71
carry printed pages 1–71; every page number on this card and its result pages
is both.

Appendix D (page 71) states that AxiomProver, an AI system for formal proof
under development at Axiom Math, produced the mathematics of the paper
autonomously, with the stated goal of formalizing Mazur's paper and improving
its estimates, and formalized it in Lean; the human author answers for the
statements and conclusions of the introduction and wrote the summary in
Section 2. Appendix C (page 71) names the formal development,
https://github.com/AxiomMath/CollatzPositiveDensity, whose human-written
challenge file fixes the definitions and hypotheses, and which reports a
successful check with the Lean comparator. A local build of it is recorded
under "Checks on record"; the comparator was not run.

## Checks on record

**A local Lean build, 2026-12-01.** The development named in Appendix C,
https://github.com/AxiomMath/CollatzPositiveDensity (Apache 2.0), was built at
commit `c2e1f71e5ac8f54292d633cda70d23853c4e2c42` with Lean
`leanprover/lean4:v4.35.0-rc2` and Mathlib at commit
`065356127b1dc0016f66b7283ce0ce2c4055aa55`, the versions its own files pin,
with no network and with writes confined to the build folder. The build ended
without error. Lean reports that its four main theorems depend on the axioms
`propext`, `Classical.choice` and `Quot.sound` and on nothing else. They are
the formal statements of Corollary 1.2, with the ordinary clock alone and with
both clocks, and of Theorem 1.3, for a target prime to 6 and for a target not
divisible by 3. The record, with the commands, the outputs and the statement
of Theorem 1.3 as Lean prints it, is on
[[../wiki/theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|the
evidence page of L13522]].

What the build checks is the formal statement, in the development's own
definitions of the two maps. It does not check that the development's proof is
the proof of the print, and its inner definitions were not compared with the
text. It is one run of Lean's kernel: the comparator and the independent
checkers were not run. It is outside the corpus's Lean tree and confers no
tier.

**Two readings of the written proof, 2026-11-30 and 2026-12-01.** Each was
made by the model Claude Fable 5.2 in a fresh session, independent of the
other, from the PDF and its text layer and without the Lean development.
Neither is a review filed under the corpus's verification rules.

- **A reading of the parts that bound the time left on a counted path:**
  Theorem 1.3 with Remark 1.4, Propositions 7.3 and 7.4, the definitions of
  Section 5 and the set-up of Section 8, Lemma 5.3, Lemma 8.2(1) and
  Lemma 15.1(1). It read Sections 3 to 8, 15 and 16 and Appendices A.3, A.4, C
  and D line by line and found no wrong step. It did not follow Theorem 14.6,
  the explicit Fourier bound of Sections 9 to 14 and Appendices A.1 and A.2,
  on which the count rests. It ran 148 exact checks of constants and
  identities, followed 39 sampled block paths at the preprint's scales, and
  recomputed the integer tables, with no failure. It notes that the placement
  of the sources in `[X/32, X)` and the bound `2^(12 δ/5)` on the values of a
  block come from inside proofs, not from statements.
- **A reading of the architecture:** every section, with Sections 3 to 8, 15
  and 16 and Appendix B derived again, and Sections 9 to 14 derived again in
  part and tested by computation. Its findings: Theorem 1.3 rests on no
  unproved statement of Mazur's; Appendix B's arithmetic recomputes; and the
  three places with least margin are in the proof of Theorem 14.6. These are
  Lemma 12.14 at gap 0, with room `4.0e-3` under the bound `77/100`; the
  budget of Case 3, with slack 0.245 percent; and four table lemmas that the
  reading confirmed in floating point only. It also found that the numerical
  mixing coefficient of Mazur's logarithmic-time manuscript, its Lemma 8.1,
  has no written proof there, only a pointer to that manuscript's Lean
  development; this feeds display (1.1) and Mazur's own theorems, not
  Theorem 1.3.

Both readings found that the proof builds on
[[mazur_2026_positive_density_log_time/_index|Mazur's logarithmic-time
manuscript]], the preprint's reference [7], which its proofs cite about forty
times. The predecessors manuscript, reference [6], is cited once, in the
introduction.

**How the two kinds of check relate.** The readings could not follow the
explicit Fourier bound by hand to the end, and could confirm some of its
tables only in floating point. The Lean build covers those steps as part of a
formal proof of the main statements. The build cannot say that the written
proof is correct, and the readings found no error in the parts they followed.

## Digest and reading status

**Read status: claims checked.** Read clause by clause against the PDF's page
images: Corollary 1.2, Theorem 1.3, Remarks 1.4 and 1.5 and Corollary 1.6
(pages 1–2); the restatement of Mazur's theorem as Theorem 1.7 with display
(1.1) (page 2); the mixing bounds of Section 2.3.3 (page 5); the residue
density and the averages ⟨·⟩_d of Section 3.2 (page 9); the weighted density
Z_j and the histogram estimate (5.8) (page 16), with the statement of
Proposition 16.5 and its deduction of (5.8) (page 65); the propagation
bound of Proposition 6.1 with Corollary 6.2 and Lemma 6.3, the period
Lemma 6.4, the class average of Proposition 6.7, and Proposition 7.1
(pages 17–22); Lemma 7.2, Propositions 7.3 and 7.4 and the proof of
Theorem 1.3 (pages 23–24); and Appendix B (pages 69–71), whose transcription
of Mazur's Section 8 quantities agrees with
[[mazur_2026_positive_density_log_time/section_8|the recipe recorded on
Mazur's card]]. Appendix B's inequalities were read, not recomputed. Section 2
was read for the architecture of the proof. For the explicit-constant ledger,
the statements and sizes it quotes were also read against the page images. These
are Proposition 4.1 (pages 10 and 13) with Lemma 4.7 (page 12); the constraints
(6.6)–(6.7) (page 18); Propositions 6.9 and 6.11 (page 20); Proposition 6.12,
Lemma 6.13 and the census (6.13) (pages 21–22); Proposition 8.4 with displays
(8.3)–(8.4) (page 25); the three cases of the Fourier bound set out on page 40,
with Lemma 13.26 (page 57) and Lemmas 14.2 and 14.3 (page 58); and Theorem 14.6
(page 59). For the terminal family that the entropy route takes over, the
definitions of Section 5.1 with Lemma 5.1 and display (5.2) (page 14), the
statement of Lemma 5.2 (page 15) and the statement of Lemma 15.7 (page 61)
were read against the page images. The Fourier bound of Sections 9–14, the
proofs of the estimates of
Sections 4–6, 8, 15 and 16 and the finite computations of Appendix A were not
checked in this reading; "Checks on record" lists what the Lean build and the
two further readings cover.

**Two residual points on the sizes read for the ledger.** From one reading;
not checked a second time. Both concern figures that
[[../wiki/research/g2_divergence/positive_density_constant/loss_ledger|the
loss ledger, which traces each level of the density constant to the
estimate that costs it]], quotes.

- The constraint (6.6) as printed (page 18) needs `d0 >= 4.326 · 2^160`,
  which is `402.2 k_j0` with `k_j0 = δ_j0/4` and `δ_j0 = 2^155.461`. The
  smaller figure `4.31 · 2^160`, which is `401.04 k_j0`, is the bound inside
  the proof of Lemma 6.4. The preprint's `d0 = 5 · 2^160` is `464.9 k_j0` and
  meets both.
- Proposition 6.9 (page 20) prints the exponent `2^352`. The reading
  computed a bound of about `2^349.6` there, so the printed exponent is about
  five times it, and the reading calls the description of `2^352` as near
  5/12 of the word length loose.

**Results.**

- [[lau_2026_explicit_positive_lower_density/corollary_1_2|Corollary 1.2]]
  (page 1): at least ⌊N/D_A⌋ odd n < N reach 1 within ⌊10.46 log n⌋ ordinary
  steps, for every N, with D_A = 2^(2^(2^163)).
- [[lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3]]
  (page 1, argued on pages 23–24): the same for every target t with 3 ∤ t,
  with the effective constant t^(−25/11)/D_A and the clock
  ⌊10.46 log(n/t)⌋.
- [[lau_2026_explicit_positive_lower_density/corollary_1_6|Corollary 1.6]]
  (page 2): convergence to 1 on a set of density one would prove the
  conjecture.
- [[lau_2026_explicit_positive_lower_density/appendix_b|Appendix B]]
  (pages 69–71): Mazur's positive-density theorem holds with cutoff D_M and
  density 1/D_M, where D_M is a tower of seven 2s topped by 173.

**Maps and logarithms.** The paper's T is the corpus's ordinary map C
(n/2 for even n, 3n + 1 for odd n), S is the Syracuse map
S(n) = (3n + 1)/2^a on odd n with a = v2(3n + 1), and log is natural:
Section 2.1.2 converts the heuristic log_{4/3} n Syracuse steps into
3.476 log n, and the 3 ordinary steps per Syracuse step on average into
10.428 log n ordinary steps, the value 3/log(4/3) that
[[shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's clock
threshold]] reaches. The clock 10.46 log n of the main results is Mazur's
523/50.

**Architecture.** The construction is Mazur's, with new constants. A backward
Syracuse path from a target t is a word of valuations; a word of length d and
valuation sum A carries weight 3^d 2^(−A), and it produces an integer source
exactly when t lies in one residue class modulo 3^d determined by the word.
The total weight of the valid words of length d is a residue density ρ_d(t).
The fine-scale mixing lemma (Proposition 4.1, stated in Section 2.3.3 on
page 5) bounds the average over the residues modulo 3^d of |ρ_d − ρ_m|,
pulled back from modulus 3^m, by 2^96 m^(−1.45) log m, and also by
2^365 m^(−1.8693) log m, whenever d ≥ m ≥ 2^80. Mazur's corresponding bound
decays like m^(−6) but carries a mixing coefficient of tower size; Sections
9–14 argue the Fourier bound behind the new lemma by Tao's black-point and
triangle decomposition, with every constant explicit. Appendix B's chain of
bounds presents Mazur's density constant as inheriting its tower from his
mixing coefficient; in Lau's count the three-fold tower D_A comes instead from
the seed, which is sought among the residues modulo 3^(d0) (Proposition 7.3,
below). The words are then grown generation by generation
from first-crossing blocks, as in Mazur's paper; a weighted density is
propagated with summable errors from generation 9853 on, terminal extensions
place the sources in [X, 32X), and the total weight bounds the number of
sources, since distinct valid words give distinct sources when t is not
S-periodic and each word's weight is at most t/s for its source s.
Proposition 7.1 obtains more than 2^(−207) t^(−25/11) X sources in [X, 32X)
for a target t that is odd, at least 16^16544, not S-periodic, and in a
residue class modulo 3^(d0), d0 = 5 · 2^160, where the generation-9853
density is large. Section 8 bounds the steps, following Mazur's Section 7.

**The effective seed.** Proposition 7.3 removes those hypotheses for every
target t with 3 ∤ t. The candidate seeds (2^a t − 1)/3, for the exponents a
that make them integers, reach t after one odd step and a halvings; by
Lemma 7.2 any 3^q consecutive candidates meet every residue class modulo 3^q
once, so two candidates lie in the required class, and as both have the same
image under S, at most one of them is S-periodic. This yields an odd,
non-periodic seed t1 with 16^16544 t < t1 < D_A t in the required class, and
Proposition 7.4 carries the count from t1 back to t. The argument needs no
case split on whether t lies on a cycle, so the constant is effective, unlike
the existential seed of
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]].

**Limits.** The density bounds are lower bounds on odd starts only; they
assert neither density one nor the existence of a natural density, and they
say nothing about a given start. The constant 1/D_A is explicit but
astronomically small, and the count is zero below N = D_A. The paper improves
the density constant, not the clock; every clock above the threshold 3/log(4/3)
is claimed in [[shaik_2026_positive_density_every_rate/_index|Shaik's paper]],
which Lau cites.

**Bearing on the corpus.**
[[../wiki/research/g2_divergence/positive_density_constant/_index|The
explicit-constant attack]] takes Corollary 1.2 as the record to beat. It takes
Propositions 6.7, 7.1 and 7.4 as held links of its sketch, at this card's read
status. From (5.8) and Proposition 6.7 it derives that the residues with
Z_j0 > 6/7 + 2^−28 have density above 2^−131.13 among the unit residues mod
3^d0, and its
[[../wiki/research/g2_divergence/positive_density_constant/loss_ledger|loss
ledger]] traces each level of D_A to the estimate that costs it. Two claims
use Theorem 1.3:
[[../wiki/theory/g2_divergence/L13524_finite_horizon_criterion/_index|clauses
(a) and (b) of L13524 are conditional on it as stated]], and
[[../wiki/theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522
is a statement about the counted paths themselves, checked by Lean against
the formal development behind the paper]]. The two hooks that follow, for
L715 and for L40's door, are prospective.
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715,
the corpus's adaptation of Mazur's Theorem 1.1]], keeps Mazur's constants, and
Corollary 1.2 states the same clock with a far larger constant, as the
[[lau_2026_explicit_positive_lower_density/appendix_b|Appendix B page]]
records. For
[[../wiki/research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer/_index|L40's
literature-transfer door]], Theorem 1.3 removes two of the three losses that
door records against Krasikov–Lagarias and Mazur, since it is effective and
covers targets on cycles, but its linear floor is zero below
x = t^(25/11) D_A, so it supplies nothing at the scales where L40's
root-uniform bound lives. Corollary 1.6 is a natural-density-one form of the
criterion that [[../wiki/research/frontiers|the frontier map's positive-density
section]] records from Mazur's predecessor note; the explicit constants come
only through Theorem 1.3, as the
[[lau_2026_explicit_positive_lower_density/corollary_1_6|Corollary 1.6 page]]
derives.
[[../wiki/research/g2_divergence/positive_density_constant/entropy_route/s10_terminal_crossing|Section 10
of the entropy route takes over the terminal first-crossing family, the
estimates of Lemma 5.2 and the omission bound of Lemma 15.7]], at this card's
read status: the statements were read and their proofs were not verified.
