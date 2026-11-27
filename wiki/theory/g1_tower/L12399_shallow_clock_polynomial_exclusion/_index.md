---
name: theory/g1_tower/L12399_shallow_clock_polynomial_exclusion
desc: Full polynomial Hankel determinants exclude a fixed shallow-interval H1 source after complete content and degree payment.
tags: []
sources: []
id: L12399
statement: |
  For the shortcut word product_(i>=1) O^(4i+8) E(OE)^i, the unique
  parity-realizing C2=x0+1 in Z_2 is irrational. This word has depths
  tending to infinity at all sufficiently late present-dominated times.
  Put q=243/64, alpha1=512/6561, alpha2=128/2187,
  v_0(C)=2C and v_n(C)=q^n v_(n-1)(C)+4alpha1^n-3alpha2^n.
  For every h>=1, the primitive integer coefficient polynomial W_h
  of det(v_(i+j+1)(C))_(0<=i,j<h) has degree h and W_h(C2)!=0.
  Its complete primitive surplus satisfies
  v2(W_h(C2))-log2||W_h||_1 >= delta*h^3-O(h^2+h log h),
  where delta=21/4-(145/54)log2(3)>103/108>0 and ||.||_1 is the
  sum of absolute coefficients. The constant in O(.) is absolute
  for this fixed word. The degree-h rational integer consumer then
  excludes every fixed rational realization, including any eventual
  shift of this parity tail. This is a polynomial construction, not
  an affine contact or an estimate for the arbitrary-H1 Schur minimum.
status: proved
tier: 0
depends_on: [L12397]
created: 2026-10-30T01:53:59Z
updated: 2026-10-30T01:53:59Z
---

# theory/g1_tower/L12399_shallow_clock_polynomial_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_proof|_proof]]: Exact binary moments and ternary coefficient content prove irrationality of one shallow-interval clock.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
derives nonvanishing, both valuation estimates, complete normalization,
and the degree-paid rational contradiction. It has no independent
whole-statement review or Lean warrant. L527 remains open.

**Dependency roles.** [[theory/g1_tower/L12397_fixed_order_hankel_obstruction/_index|L12397 supplies
the fixed formal word's tending-depth property and normalized state
recurrence]]. Its fixed-order affine obstruction remains valid: the
polynomial here uses a different, unnormalized matrix.

**Significance.** This excludes the shallow-interval source without a
bound for every affine determinant order. The proof uses exact binary
moment nonvanishing and common ternary coefficient content. Polynomial
degree h is part of the integer consumer; the cubic surplus is not an
affine margin. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/_index|polynomial-clock research account]]
states the full L527 gap and the nonstationary controls.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence/_index|exact finite evidence entry point]].
The finite computations test the formulas and retained controls; the
all-h conclusion rests on the proof, not the finite grid.

**Literature comparison.**
[[../library/rochev_2011_q_series_linear_independence/_index|Rochev's q-series
construction motivates the determinant]]. Its published Theorem 1.1
also covers this source at the statement level. Its full proof is not
verified here and is not a premise of the displayed derivation.

## Roadmap

The stated restricted exclusion is established at author scope. Uniform
nonstationary forcing estimates and the whole H1 supplier remain open
in the linked research account.
