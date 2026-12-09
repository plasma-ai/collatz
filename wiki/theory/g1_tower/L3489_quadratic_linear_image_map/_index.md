---
name: theory/g1_tower/L3489_quadratic_linear_image_map
title: Quadratic sections preserve their image in a linear carry kernel
desc: |
  An integral image-preserving map gives an explicit finite correction norm and a conditional uniform ceiling in the quadratic lift norm.
tags: []
sources: []
id: L3489
statement: |
  Let f in the formal power series ring over Z have nonnegative coefficients, p>=3 odd, theta=2/p,
  and A1,C,B in Z[q] satisfy H=A1 f+(p q-2)C f^2-B=O(q^(M+1)),
  where M>=L>=1,
  deg A1,deg B<=L and deg C<L. Set c0=f(0), g=f-c0, h=ord g,
  V=[Cf]_(<L), U=c0 C+V, P=A1+(p q-2)U, and
  Btilde=B+(p q-2)c0 V. Then P f-Btilde=O(q^min(M+1,L+h)),
  both polynomials have degree<=L, and their degree-cleared evaluated pair
  is exactly that of (A1,B). For D_L(R)=sum_i |R_i|2^i p^(L-i) and
  F_L=sum_(i<=L)f_i theta^i, D_L(P)<=D_L(A1)+4(c0+F_L)D_L(C).
  For one positive 3x+1 orbit with fixed N=x0+1 and
  Omega_L=(N+F_L)/N, put (a,b)=(3^L A1(theta),3^L B(theta)) and
  W=D_L(A1)+D_L(C). Then |aN+b|<=4N^2 Omega_L^2 W.
  If d=gcd(a,b)>0 and aN+b!=0, the fully primitive gain
  2^v2((aN+b)/d)/(W/d) is at most 4N^2 Omega_L^2, also for the rational
  lift quotient norm. Conditionally on sum_(i<t)1/x_i<=K on the same
  distinct positive prefixes, this ceiling is uniformly
  16(N-1)^2 exp(2K/3). No comparison of minimum W lift to |a|+|b| is asserted.
status: proved
tier: 0
depends_on:
  - L3480
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Quadratic sections preserve their image in a linear carry kernel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3489_quadratic_linear_image_map/_proof|_proof]]: Complete author-recorded argument with its hypotheses and scope.

***

The [[theory/g1_tower/L3489_quadratic_linear_image_map/_proof|proof establishes the stated clauses]] at author-recorded tier 0. No independent review or Lean proof is claimed.

The map preserves the actual evaluated pair, its full gcd and its positive-integer root exception. The cutoff may fall to L+1. The signed envelope uses evaluated height; the map uses a coefficient lift norm. A bound relating those norms remains open. The uniform reciprocal hypothesis is stated explicitly and is not independently established on this card.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|signed-value research argument locates this result in the whole-target sketch]]. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence/_index|re-runnable exact evidence checks the declared finite domains and controls]]. Finite computations do not replace the general proof or establish a cofinal H1 gain.

**Verification record.** The statement and proof are author-recorded. The linked checker reconstructs the finite examples with integer and rational arithmetic; it confers no independent verification tier.

## Roadmap

The stated integral image-preserving map and conditional quadratic lift-norm ceiling are closed at author standing (tier 0; no independent review or Lean formalization). Relating the evaluated height to the coefficient lift norm and discharging the uniform reciprocal hypothesis in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|the signed-values sketch]] remain open.
