---
name: theory/g1_tower/L3735_centered_outer_corrections
title: Normalized centered outer corrections with complete Gram energy
desc: Centering outer-factor ratios preserves the entire time-zero row; full time-shift directions admit periodic controls and spatial rescaling pays the logarithmic normalization exactly.
tags: []
sources: []
id: L3735
statement: |
  For any finite integer graph F_N=sum_(t<N)s^t u^x_t, odd a>=3,
  K>=0 and finite P contained in the positive integers, set
  d_j=2^(K-j)a^j and let A_j be the positive-constant time outer
  factor of 1+|F_N(s,u^d_j)|^2. Let V(u) span the complete time
  polynomials D_j=A_j-(A_j(0,u)/A_0(0,u))A_0, 1<=j<=K,
  and s^p A_0, p in P. Then h=(A_0-proj_V A_0)/A_0 is a
  measurable parameter-Hardy multiplier with h(0,u)=1 and pointwise
  complete energy e=||A_0-proj_V A_0||_2^2=N+1-b*Gamma^dagger b.
  It satisfies A_0(0,u)^2<=e<=N+1. If L=integral log e, rescaling
  h by exp(L/2)/sqrt(e) gives complete energy exp L and exactly zero
  integrated logarithmic normalization; M_N<=L<=log(N+1).
  Increasing K or P cannot increase L. The bare dilation family has
  e=N+1 at the signed fixed point, whereas inclusion of its period p
  gives e<=2(p+1)-(p+1)^2/(N+1) for every pure period-p source and
  N>=p. These are complete finite-cut formulas, not a cofinal H1 bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# Normalized centered outer corrections with complete Gram energy

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3735_centered_outer_corrections/_proof|_proof]]: Canonical polynomial factors, full orthogonal projection and an explicit spatial normalization give the exact energy and its scope.

[[theory/g1_tower/L3735_centered_outer_corrections/evidence/_index|evidence/]]: Exact signed and quinary periodic controls verify the complete shifted-factor Gram, including every terminal coefficient.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs
the factors and normalized multiplier and retains all terminal coefficients.
The Gram matrix Gamma and vector b use the full coefficient inner product.
Their pseudoinverse denotes orthogonal projection, allowing rank changes.
The parameter u is on the spatial circle; no bidisk-origin optimizer is
identified with a spatial Laurent optimizer.

The [evidence](evidence/_index.md) checks the finite periodic controls.
The analytic construction is not inferred from numerical factorization.

**Role.** The
[[theory/g1_tower/L3734_source_dilation_balance/_index|source dilation balance]]
suggests these mixed directions, but its identity is not a premise of this
general finite-graph construction. The
[[theory/g1_tower/L3736_complete_return_energy_overrun/_index|exact complete-return overrun]]
shows why an old saving must be recomputed in the new metric. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport|source-dependent cumulative estimate]]
is still missing.

## Roadmap

The construction and finite-cut assertions are closed. A bound for L on
cofinal cuts of one ordinary H1 source remains open. Fixed-cut convergence
of increasingly large correction spaces is not that estimate.
