---
name: theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel
title: 'L1164: height transport and energy permit nonexponential peaks'
desc: An exact geometric-height model obeys every split inequality, conjugate symmetry, superpolynomial decay and linear formal Fourier energy, but no exponential bound.
tags: []
sources: []
id: L1164
statement: Let a_j be independent with P(a_j=a)=2^(-a) for positive integers a, and A_k their sum, A_0=0. There are real even functions F_n on the units modulo 3^n, with values in [0,1], such that F_n(xi)<=E F_(n-k)(xi 2^(-A_k)) for every n>=1, 0<=k<n and unit xi. For every B>0, sup F_n=O_B(n^(-B)), but sup F_n is not O(exp(-c n)) for any c>0. Their primitive energies sum_(3 not dividing xi) F_n(xi)^2 equal 1/6 plus a nonnegative summable error. Assigning these coefficients at each exact conductor and coefficient one at zero gives total formal Fourier energy 1+n/6+O(1). No probability law with these coefficients is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# L1164: height transport and energy permit nonexponential peaks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_proof|_proof]]: Geometric-height congruences give all split inequalities exactly; damping gives superpolynomial but nonexponential peaks with linear energy.

***

The [[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_proof|explicit height-law construction]]
shows that absolute-value transport, even with superpolynomial decay and
linear total Fourier energy, does not supply an exponential bound.
The construction is even and nonnegative as a function of frequency. It
is not asserted to be positive definite, or to be the Fourier transform
of a Syracuse distribution.

The relevance to the [[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|open actual core estimate]]
is a limitation on a proposed proof input, not a counterexample to that
estimate. The [[research/models_computation/tao_power_rate/phase_and_passage_tests|actual phase decomposition]]
retains the head coefficients discarded by this transport inequality.

## Standing and verification

Proved, author-recorded, tier 0. The complete construction and asymptotic
estimates are elementary and require no numerical certificate. The proof
also gives an exact counterexample to a compact linear-width plateau
proposed for the same purpose. There is no independent review or Lean proof.

## Roadmap

No author-level gap remains in this countermodel. Exponential mixing of
the actual law still needs additional compatibility, as stated in the
[[research/models_computation/tao_power_rate/_index|density-rate sketch]].
