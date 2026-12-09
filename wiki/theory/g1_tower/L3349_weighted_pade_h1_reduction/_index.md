---
name: theory/g1_tower/L3349_weighted_pade_h1_reduction
desc: Positive injectivity pays the full real-source norm, and rational Hankel jumps reduce arbitrary-H1 exclusion to one cofinal weighted primitive-quotient estimate.
tags: []
sources: []
id: L3349
statement: |
  Suppose one positive integer 3x+1 orbit satisfies H1. Set Y_t=x_t+1,
  Y=Y_0, and f(q)=sum_j 2^j q^(s_j), retaining every even-step source
  term. Then S_n=sum_(s_j<=n)2^j(2/3)^(s_j)=O_Y(n+1).
  The rational linear complexity of f_1,f_2,... has unbounded jump
  orders n. At each such order the integer Pade kernel
  K_n={P in Z[q]:deg P<=n, [Pf]_k=0 for n<k<2n}
  has rank two and its image (u,v)=3^n(P(2/3),[Pf]_(<=n)(2/3))
  has rank two. Use weights omega_l=2^l 3^(n-l) on the coefficients
  of P in L3348, and let mu_n be its exact primitive-guard Euclidean
  quotient minimum for the prime three. Write bar_mu_n=mu_n/3^n.
  Every such order obeys
  bar_mu_n >= (4/3)^n/[Y(1+S_n)sqrt(n+1)].
  Consequently a cofinal upper bound
  log2(bar_mu_n)<=2n/5+o(n) on every hypothetical positive-integer H1
  source would imply L527; that upper bound is not proved here.
  For any integer basis P_1,P_2 of K_n and C_i=[P_i f]_(<=n),
  P_1 C_2-P_2 C_1=kappa q^(2n), kappa a nonzero integer.
  If E is the weighted coefficient Gram matrix of this basis, the
  square of the metric covolume of the primitive slope-divisibility
  lattice is 9 det(E)/odd(kappa)^2. This is an exact complete-content
  identity, not an upper estimate for the selected lattice minimum.
status: proved
tier: 0
depends_on: [L577, L601, L3348]
created: 2026-10-27T03:05:00Z
updated: 2026-12-09T09:10:34Z
---

# theory/g1_tower/L3349_weighted_pade_h1_reduction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_proof|_proof]]: Telescoping positive-state factors control the source norm; full Pade contact and exact odd saturation isolate the remaining cofinal arithmetic estimate.

[[theory/g1_tower/L3349_weighted_pade_h1_reduction/evidence/_index|evidence/]]: Exact specialized Pade contact, weighted primitive minima and distinct-positive-orbit source bounds, including finite integer-root controls.

***

**Standing.** Author-recorded, tier 0. This is a conditional reduction
and exact norm identity. L527 and the cofinal upper bound remain open.
The [proof](_proof.md) uses one fixed positive integer throughout.
It has not received independent review.

The [driver](evidence/main.py) checks specialized source kernels,
their exact contact determinants, the complete odd quotient, positive
finite orbit identities, and cyclic and multiplier-five controls.
Run with
`uv run --no-sync python -O wiki/theory/g1_tower/L3349_weighted_pade_h1_reduction/evidence/main.py`.
It takes a few seconds. Its finite upper certificates are not an
asymptotic bound for a single infinite orbit.

## Dependency roles

[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies the unbounded deep odd runs]],
and [[theory/g1_tower/L601_tape_infinitude_form/_index|L601 supplies positive-integer divergence and injectivity under H1]].
[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348 supplies full Pade image rank and the weighted odd-content quotient]].
No source-family identification or inverse norm premise is imported.

The sufficient upper bound is target-equivalent on actual H1 sources:
if L527 holds, those sources do not exist; the converse is the proved
implication. It is not an independently confirmed strictly weaker keystone.

## Roadmap

The stated conditional H1 reduction and real-source norm identity are closed at author standing (tier 0; no independent review or Lean formalization). Proving the cofinal weighted primitive-quotient upper bound needed to resolve [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remains open.
