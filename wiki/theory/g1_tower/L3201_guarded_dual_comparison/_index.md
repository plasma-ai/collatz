---
name: theory/g1_tower/L3201_guarded_dual_comparison
desc: A fixed norm and source horizon bound the guarded primitive gain by its real dual width, with an explicit root-cost correction.
tags: []
sources: []
id: L3201
statement: |
  Let M be an integer, H>=1, h a norm on R^2, phi(a,b)=aM+b,
  r=(1,-M), and Gamma=max_{z!=0}|phi(z)|/h(z). Let mu_H be the
  minimum h(a,b) over integer pairs with a odd, gcd(a,b)=1,
  phi(a,b) nonzero and divisible by 2^H. Then
  Gamma/(1+Gamma h(r)/2^H) <= 2^H/mu_H <= Gamma.
  Every primitive integer pair with nonzero phi also satisfies
  2^{v2(phi)}/h(a,b) <= Gamma. No bound uniform over changing
  norms or horizons is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:17:24Z
---

# theory/g1_tower/L3201_guarded_dual_comparison

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3201_guarded_dual_comparison/_proof|_proof]]: An odd-integer rounding on one affine level gives the lower bound, and nonzero integer evaluation gives the upper bound.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is a two-dimensional norm argument. It is not a prohibition on affine
exclusion proofs, and it gives no automatic equivalence for changing norms.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/scope|scope analysis]] gives a varying-norm counterexample,
a nonconvex control and a formal H1 family excluded by affine certificates
despite bounded real carry width.

## How to verify

Read the proof. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/_index|finite evidence]] checks
105 fixed-norm instances and the scope controls. It does not replace the proof.

## Roadmap

The fixed-norm inequality is closed at author standing. Uniform control of
the correction term for a changing family is a separate obligation.
