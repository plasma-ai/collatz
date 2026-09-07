---
name: library/mazur_2026_positive_density_log_time/theorem_1_1
title: 'Theorem 1.1: explicit positive-density convergence in ordinary logarithmic time'
desc: |
  For fixed explicit c > 0 and X0, every integer X >= X0 has at least cX
  positive starts n < X reaching 1 within (523/50) log n ordinary steps.
  Version 2 statement checked; the native L715 claim records adaptation standing.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, Theorem 1.1 and Section 8.
created: 2026-09-06T22:00:00Z
updated: 2026-09-07T00:00:00Z
---

# Theorem 1.1: explicit positive-density convergence in ordinary logarithmic time

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

***

## Statement

Use the **ordinary** Collatz map `T(n) = n/2` for even `n` and
`T(n) = 3n + 1` for odd `n`. (The paper's `T` is the corpus's `C`, implemented
as `Collatz.collatzC`; the corpus uses `T` for its shortcut map.) Let `tau(n)`
be the least nonnegative integer `t` such that `T^t(n) = 1`, or infinity if no
such `t` exists. This is the total time to reach 1, not first-descent stopping
time; `tau(1) = 0`. All logarithms below are natural.

For the positive rational `c` and positive integer `X0` specified in
[[library/mazur_2026_positive_density_log_time/section_8|Section 8]], every
integer `X >= X0` satisfies

    #{n in N : 1 <= n < X and tau(n) <= (523/50) log n} >= c X.

The coefficient is exactly `523/50 = 10.46`. Each application of `3n+1`
and each subsequent division by two counts separately. The endpoint condition
is strictly `n < X`, and the bound is proportional to `X`, not to the number
of odd starts or to a logarithmically weighted count.

In particular, the set in this statement has lower natural density at least
`c > 0`: the liminf of its counting ratio is positive. The theorem asserts
neither the existence of the density limit nor that the limit is one, and it
does not establish convergence for every start. The constants are fixed before
`X` is chosen. Their finite definitions do not imply feasible numerical values.

## Proof and read status

**Read status: claims checked; proof not independently verified here.** The
statement and map, time, cutoff, and density conventions were checked against
page 1 of the
[version 2 paper](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).
The proof is assembled on page 13 from Sections 2-8; the
[[library/mazur_2026_positive_density_log_time/_index|source digest]] maps its
main interfaces.

The public formal declaration is
`CollatzPositiveDensity.positive_density`. Its predicate asks for a
nonnegative integer iterate count within the real logarithmic bound that reaches 1;
a least hitting time is not needed to express that predicate. See the
[[library/mazur_2026_positive_density_log_time/formalization|formalization record]]
for exact source pins, theorem correspondence, and check scope.

## Native counterpart

[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
records the same theorem using `Collatz.collatzC`, with public counting bound
`Collatz.L715.positive_density` and named statement parts assembled in
`Collatz.L715.claim`. Its bounded hitting witness is equivalent to the least
hitting time used above. Its exact coefficient and cutoff are defined by the
same Section 8 recipe. The claim card records native proof standing; this
source page's read status does not assert an independent audit of the paper.
