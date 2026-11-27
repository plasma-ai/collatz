---
name: theory/g1_tower/L3734_source_dilation_balance
title: Complete source dilation balance with paid endpoints
desc: The two spatial dilations retain exact joint correlations, a bounded signed inverse-weight balance and a complete phase identity; their bare geometric outer correction has growing energy.
tags: []
sources: []
id: L3734
statement: |
  Fix odd a>=3, c in {-1,1}, one positive integer shortcut source n,
  N>=1 and F_N(s,u)=sum_(t<N)s^t u^x_t. Put G=F_N(s,u^2),
  H=s u^c F_N(s,u^a), R=G-H, B=u^(2n)-s^N u^(a*x_(N-1)+c),
  and J=sum_(t<N-1,x_t even)s^(t+1)(u^x_t-u^(a*x_t+c)).
  Then R=B+J and ||R||_2^2=2+2e_N, where e_N counts these even
  internal steps. For Z_theta=H+theta R and
  Lambda(U)=2 Re integral U integral_0^1 conjugate(Z_theta)/
  (1+|Z_theta|^2) dtheta, Lambda(R)=0 and |Lambda(J)|<=2.
  The complete phase factorization of H+R gives
  0<=Q_sc=S_sc<=log(3+2e_N), with Q_sc,S_sc defined in the proof.
  If A_d is the positive-constant time outer factor of
  1+|F_N(s,u^d)|^2, the normalized trial (A_a/A_2)^(1/2)
  has complete energy between N-e_N and N+1. Consequently this
  particular trial has unbounded energy on every infinite positive orbit,
  including periodic controls; no general H1 supplier is refuted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# Complete source dilation balance with paid endpoints

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3734_source_dilation_balance/_proof|_proof]]: Termwise source cancellation, differentiation along the full coupled segment and exact outer normalization prove the balance and its geometric-trial lower bound.

[[theory/g1_tower/L3734_source_dilation_balance/controls|controls]]: Joint fourth moments, opposite heat orders, normalization losses and complete depth-return products delimit what the dilation identity can supply.

[[theory/g1_tower/L3734_source_dilation_balance/evidence/_index|evidence/]]: Exact source identities, mixed moments, two independent endpoint expansions, opposite heat-sign certificates and complete depth-return products.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
both endpoints, every internal even-step defect, and the complete inverse
weight. All integrals are normalized Haar integrals in time and space.
The shortcut map is x/2 at an even state and (ax+c)/2 at an odd state.

The [finite controls](controls.md) distinguish this joint balance from a
one-step marginal comparison, and give exact low-coupling and depth tests.
The [evidence](evidence/_index.md) checks their finite arithmetic; the
analytic identities are proved without numerical integration.

**Role.** The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport|dilation-to-return comparison]]
would have to transport this weight to the complete return metric. Equal
marginal masses alone do not do so. The
[[theory/g1_tower/L3735_centered_outer_corrections/_index|centered outer construction]]
uses signed directions outside the bare geometric trial's obstruction.

## Roadmap

The stated identities and the declared-class lower bound are closed.
Bounding cumulative complete return costs for one H1 source remains open.
