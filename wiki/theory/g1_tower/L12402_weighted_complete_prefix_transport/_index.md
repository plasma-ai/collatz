---
name: theory/g1_tower/L12402_weighted_complete_prefix_transport
desc: A complete weighted contact metric retains the original integer consumer and pays the entire prefix matrix.
tags: []
sources: []
id: L12402
statement: |
  For w=2/3 and complete integral contacts K(n,N), define
  ||J_G^w(Q,R)||^2=4^G sum_j w^(2j)(q_j^2+r_j^2)
  +9^G(Q(w)^2+R(w)^2), G>=n. In any nonempty exact binary class
  at level t, a complete difference basis of largest norm B gives
  Theta=2^(t+1)mu>=2^(t+1)/B, where mu is the full odd-dual minimum.
  At one fixed ordinary integer C, Theta<=sqrt(C^2+1).
  For a complete source decomposition F=P+2^E z^a F_local with
  nonnegative integral coefficients of P and deg P<a, the lift
  (Q,R)->(Q,QP+2^E z^a R), at grade G+a and order N+a, has
  norm at most ||M||_op times the original weighted norm, where
  M has rows (3^a,0) and (3^a P(w),2^(a+E)). Its value gains exactly a+E
  binary orders under 3^a C_orig+3^a P(w)=2^(a+E)C_local.
  On a divergent positive integer orbit the complete real source mass
  is finite, but this does not remove the stated prefix matrix price.
status: proved
tier: 0
depends_on: [L12393, L6000]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T05:08:16Z
---

# theory/g1_tower/L12402_weighted_complete_prefix_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12402_weighted_complete_prefix_transport/_proof|_proof]]: Complete dual pairing and weighted convolution prove the original-source bounds without deleting any kernel direction.

***

Author-recorded, with no independent or formal verification claim. The
exact argument is in [_proof.md](_proof.md). No whole-L527 conclusion follows.

**Dependency roles.** [[theory/g1_tower/L12393_paid_order_transport/_index|L12393 supplies the complete binary class and metric-transport framework]]. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite distinct-orbit reciprocal bound used for real summability]].

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|nonstationary selection sketch]] states the role of this
result and the remaining arbitrary-H1 supplier. Its
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|evidence owner]] gives the complete replay domain.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/main.py`.

## Roadmap

The stated result is closed at author scope. The linked sketch keeps
adaptive original-source selection and its nonvanishing/content prices open.
