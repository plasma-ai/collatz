---
name: theory/g1_tower/L3188_primitive_gain_rationality
desc: Unrestricted primitive binary gain at a fixed planar norm is infinite exactly on irrational two-adic slopes.
tags: []
sources: []
id: L3188
statement: |
  Let h be a rational polyhedral norm on R^2 and rho in Z_2. Define
  G(rho) as the supremum of 2^v_2(u*rho+v)/h(u,v) over primitive
  integer pairs (u,v) with u*rho+v nonzero. If rho is irrational,
  G(rho)=infinity. If rho=p/q with gcd(p,q)=1 and q positive odd,
  G(rho)=max_{h(z)<=1}|p*z_1+q*z_2|. The rational supremum need not
  be attained by a primitive pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:12:18Z
---

# theory/g1_tower/L3188_primitive_gain_rationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3188_primitive_gain_rationality/_proof|_proof]]: Dyadic collisions prove the irrational case and integral slices recover the rational evaluation width.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) uses
pigeonhole collision and rounding on a one-dimensional integral slice.

[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 identifies the full-content lift cost with such a quotient norm]].
This theorem explains why an unlimited-future search is not a finite-valued
diagnostic on an irrational word. It does not refute an arithmetic H1 height
estimate. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/_index|prefix-capped replacement]]
keeps the information budget explicit.

## How to verify

Check both bounds in the proof and the nonattainment example $h=\ell^1$,
$\rho=3$. No computation or external theorem is needed.

## Roadmap

The stated fixed-norm dichotomy is complete. It does not determine growth
when the norm changes with a growing orbit prefix.
