---
name: theory/g2_divergence/L4836_corrector_smallness_controls
title: "Small carries and contracting return products do not control phase error"
desc: "An actual all-odd family has bounded carries but unbounded Haar error; a specified shallow formal word has polynomial return products and unbounded future carries."
tags: []
sources: []
id: L4836
statement: |
  For the positive ternary source n=2^m-1 and N=m, define
  P_N=sum_(t<N)s^t u^(3^o_N x_t) and
  H_N=sum_(t<N)s^t u^(x_N 3^o_t 2^(N-t)). Then
  R_m(t)=1-(2/3)^(m-t) lies in (0,1), max_(t<m) R_m(t)/x_t
  is at most 1/(2^m-1), but ||P_m-H_m||_2^2=2m.
  Separately, the formal word built from A=110 and B=10 by the threshold
  rule in the proof has cofinally many full-pd starts of depth two,
  polynomial homogeneous growth and a finite real affine source sum.
  At block boundary i its future corrector lies between
  2(i+100)/9 and 5(i+101)/6 and is unbounded. Starting at the fixed
  ordinary source 3, this prescribed word fails actual parity at time 3.
  No ordinary-integer realization of its entire word is asserted.
status: proved
tier: 0
depends_on: [L4835]
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:23:38Z
---

# Small carries and contracting return products do not control phase error

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4836_corrector_smallness_controls/_proof|_proof]]: Author proof of L4836: An actual all-odd family has bounded carries but unbounded Haar error; a specified shallow formal word has polynomial return products and unbounded future carries.

***

**Standing.** Author-recorded proof, tier 0. [[theory/g2_divergence/L4835_endpoint_pullback_corrector/_index|L4835 supplies the exact pullback coordinates]]; this result excludes two attempted estimates from those coordinates alone.

The all-odd family refutes phase smallness inferred uniformly from bounded or relatively small carries. It does not refute a permanent source-dependent signed logarithmic correction. The second construction is explicitly a formal control, not a divergent integer Collatz orbit. Its missing fixed-source condition is displayed rather than assumed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/evidence/_index|exact evidence checks the all-odd family and 2,000 threshold blocks]]. The infinite assertions follow from the proof, not from a numerical prefix.

## Roadmap

The two stated controls are proved at author standing. They leave a signed nonlinear correction using the exact ordinary source open. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/_index|The signed residue construction states the remaining payment and its controls]].
