---
name: theory/g1_tower/L11701_scalar_ternary_absorption_obstruction
desc: |
  A uniform scalar correction cannot absorb the full ternary index at
  the proposed nonlinear covering scale; coupled corrections remain open.
tags: []
sources: []
id: L11701
statement: |
  Use the nonlinear grammar, binary head-zero lattice Lambda_0, weights W,
  and R of L11700 with f_i=(2/3)^c_i. Set
  H=max_(0<=j<=n)[j(m+n-j)+c_(m-j)+17m],
  G=H-[n(m+17)-16]. For all sufficiently large r there is no nonzero
  v in Lambda_0 with W(v)<=R/3^G. Thus the sufficient mechanism that corrects
  an arbitrary residue modulo 3^G using one fixed unit-ternary direction,
  while paying its worst-case multiplier by the budget R, is unavailable.
  This does not refute the price of the specified affine coset, a smaller
  multiplier for its actual phase, or corrections using several directions.
status: proved
tier: 0
depends_on: [L11700, L11697]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:12:34Z
---

# theory/g1_tower/L11701_scalar_ternary_absorption_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11701_scalar_ternary_absorption_obstruction/_proof|_proof]]: A subquadratic lower norm bound exceeds the negative quadratic scalar threshold.

***

The [proof](_proof.md) is author-recorded, tier 0. Its obstruction applies
to the displayed sufficient scalar threshold. No lower bound on the actual
specified coset is claimed.

**Dependency roles.**
[[theory/g1_tower/L11700_binary_triangular_profile/_index|L11700 supplies the lower bound for every nonzero binary direction]].
[[theory/g1_tower/L11697_ternary_guarded_source_coset/_index|L11697 supplies the exact ternary modulus and its nonempty guarded coset]].
Their combination decides between a uniform scalar correction and a
coupled correction; it leaves
[[theory/g1_tower/L11699_eventual_coset_price/_index|the coupled estimate]] open.

## Roadmap

The scoped obstruction is proved. The
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/_index|fixed-source route]]
still permits several directions, a bound tailored to the actual affine
phase, or a cheaper nonroot guard without the full ternary refund.
