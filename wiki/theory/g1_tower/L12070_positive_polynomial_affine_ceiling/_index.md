---
name: theory/g1_tower/L12070_positive_polynomial_affine_ceiling
desc: "Every positive-coefficient polynomial certificate is within two bits per degree of the optimal positive affine source-class certificate."
tags: []
sources: []
id: L12070
statement: |
  Let q=2^K with K>=1 and rho odd, 0<rho<q. Define h=min(a+b) over positive integers a,b with a*rho+b=0 modulo q, and t=min max(p,s) over positive integers p,s with p=rho*s modulo q, without a coprimality restriction. Then q<=h*t<2q, and the supremum B1 of nu-log2 H over primitive positive affine integer polynomials on rho+qZ equals log2(q/h), where nu is the exact binary fixed-divisor exponent and H is coefficient L1 height. For every nonzero integer polynomial P of degree e>=1 with nonnegative coefficients, height H and binary fixed-divisor exponent nu on that class, (nu-log2 H)/e <= log2 t+v2(e!)/e < B1+2. These statements include fully primitive positive compressed-pencil determinants and impose no dimension or degree bound. [map: binary source-class polynomial certificates]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:41:08Z
---

# theory/g1_tower/L12070_positive_polynomial_affine_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_proof|_proof]]: Author proof of L12070.

***

The argument is author-recorded at tier 0. No independent verification, K classification, or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/_index|The research sketch]] states the application and exact remaining gap. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/evidence/_index|The portable evidence]] checks the finite controls and does not replace the universal argument.

## Roadmap

The stated result is complete at author standing. The remaining L527 supplier is an actual-word cofinal height estimate; this result supplies no such estimate.
