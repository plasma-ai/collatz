---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence
desc: |
  An algebraic seed of degree D forces every fixed-size cluster of
  positive one-runs and zero-gaps to have limiting start-position
  ratio at most D log_2(3). Unbounded cluster ratios force
  transcendence, without a recurrence or finite Mahler representation.
tags: []
sources: []
id: L823
statement: |
  Let d_j,g_j be positive integers for j>=0, let r_0=0 and
  r_{j+1}=r_j+d_j+g_j, and let
  w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}....
  Put O_t=sum_{s<t}w_s and
  nu(w)=-sum_{t>=0}w_t 2^t/3^{O_{t+1}} in Z_2.
  If nu(w) is algebraic of degree D over Q, then for every fixed
  integer J>=1,
  limsup_{k->infinity} r_{k+J}/r_k <= D log_2(3).
  Consequently, if
  sup_{J>=1} limsup_{k->infinity} r_{k+J}/r_k = infinity,
  then nu(w) is transcendental. This sufficient condition holds
  whenever there exist h>=1, eta>1 and j_0>=0 such that
  r_{j+h}>=eta r_j for every j>=j_0.
  Every finite binary prefix preserves the seed's algebraic
  degree, including transcendence.
status: proved
tier: 1
depends_on: []
created: 2026-10-20T00:00:00Z
updated: 2026-12-04T02:58:42Z
---

# theory/g1_tower/L823_lacunary_run_seed_transcendence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_proof|_proof]]: A universal common-denominator bound for literal prefix heights
and fixed-dimensional S-unit approximation bound every finite
cluster under an algebraicity assumption. Includes arbitrary
bounded-gap dyadic schedules and the cascade's rational exclusion.

[[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/_index|evidence/]]: Retained independent review, contract grade and exact finite controls for the finite-cluster criterion and its primitive-matrix application.

***

**Area frame.** [[theory/g1_tower/_index|The tower chapter studies
arithmetic exclusion of infinite parity schedules]]. This claim supplies
a sufficient exclusion independent of DIV* and H1.

## Significance

The criterion concerns the positions of whole run starts. It requires
neither a linear recurrence nor an upper growth bound. The proof groups
a fixed number of signed S-units after a moving tail. The number of
units may depend on a hypothetical number field containing the seed,
but is fixed before the starting index varies.

In particular, a rational seed requires
`limsup r_(k+J)/r_k <= log_2(3)` for every fixed J.
The contrapositive may use an infinite subsequence of clusters;
uniform multiplicative growth at all starting indices is unnecessary.

[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|L821
applies this criterion to primitive-matrix schedules]].
For every D≥1 and every bounded sequence of positive integers g_j,
it also applies to the
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/_index|paired
dyadic family W_{D,g}]], with no periodicity condition on g. The
application and its exact remaining complement are proved in
[_proof.md](_proof.md).

The cascade tower of
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822]]
has three-run clusters with start-position ratio tending to 125/76,
which exceeds log_2(3). Thus it also passes this theorem's rational
exclusion test, after removal of its initial zero. Its short runs
prevent uniform lacunarity; no transcendence conclusion for that word
is supplied.
No conclusion for arbitrary DIV*/TENDING words or the whole L527 horn
follows.

## How to verify

Read [_proof.md](_proof.md), checking the prefix-height bound, the
order of the local valuations, and the order in which K, the block
count, and δ are fixed. The external input is
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
Theorem 4 in its exact-unit specialization]], at claims-checked
source standing with its proof read. The proof is not computational;
finite examples cannot verify the quantified hypothesis.

## Current standing

Proved, tier 1, under the exact outside-statement correction condition
in the [independent grade](evidence/verify/grade.md), examined on 2026-10-20.
The independent reviewer and contract grader were distinct, each using
gpt-6-astra in a fresh context, separate from authorship. Their complete
[verification package](evidence/verify/_index.md) retains the original
subject, full adverse and favorable findings, source examination,
keepers and record-based independence qualifications.

The original broad polynomial-growth consequence is **refuted-as-stated**;
the original unqualified consequence bundle received **proof defective;
statement unresolved**. The final proof paragraph differs from the reviewed
text by exactly the replacement prescribed by the grade: `r_k ~ C k^p`
gives fixed-cluster ratio one, while polynomial comparability alone does
not. Both arguments and the counterexample were already in the original
review. The reviewer did not examine the later proof bytes. Both theorem
statements and all other examined mathematics remain unchanged; the source
map and correction snapshots retain the comparison.

That condition is fulfilled before accepting L821's consuming deduction.
L823 is also accepted before L824's separate dependency-ordered grade,
with its consumed telescope and finite-deletion interface unchanged and
nonstale. No alternative analytic coset argument or full tower-horn result
is accepted. The published Subspace Theorem input remains explicit.
The mathematical result is credited to Plasma AI; no Lean proof is asserted.

## Roadmap

- [x] Independently examine the whole theorem and its applications,
  retaining the exact polynomial-boundary correction condition.
- [ ] Exclude integer seeds in the surviving class
  `limsup r_(k+J)/r_k <= log_2(3)` for every fixed J.
