---
name: library/mazur_2026_positive_density_log_time/corollary_1_2
title: 'Corollary 1.2: the 10.48 ordinary-time bound'
desc: |
  The same explicit density constant and cutoff work with the weaker time
  coefficient 262/25 = 10.48. This is the version 2 corollary, not its sharper
  main theorem.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, Corollary 1.2.
created: 2026-09-06T22:00:00Z
updated: 2026-09-07T00:00:00Z
---

# Corollary 1.2: the 10.48 ordinary-time bound

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

***

With exactly the ordinary map, least reaching-one time (not first-descent
stopping time), natural logarithm, density constant `c`, and cutoff `X0` of
[[library/mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]], every
integer `X >= X0` satisfies

    #{n in N : 1 <= n < X and tau(n) <= (262/25) log n} >= c X.

Here `262/25 = 10.48`. The paper deduces this by inclusion from Theorem 1.1:
for `n >= 1`, `log n >= 0`, and `523/50 < 262/25`.
Version 2's sharper headline coefficient is **10.46**; 10.48 is retained as an
explicitly weaker corollary with the same constants.

**Read status: claims checked.** Statement and the displayed one-step deduction
were read on page 1 of the
[version 2 paper](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).
This does not independently verify the main theorem on which the deduction
depends. The public formal declaration is
`CollatzPositiveDensity.positive_density_ten48`; see the
[[library/mazur_2026_positive_density_log_time/formalization|formalization record]].

The native counterpart is `Collatz.L715.positive_density_ten48`, linked from
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]].
It is derived by clock monotonicity from the native sharp `523/50` bound and
uses the identical fixed coefficient and cutoff; it is not a second source
of density or a stronger theorem.
