---
name: theory/g1_tower/L3192_integer_gain_saturation
desc: An integer evaluation line supplies primitive exact-bit directions approaching the complete real quotient width.
tags: []
sources: []
id: L3192
statement: |
  Let C be an origin-symmetric convex polygon in R^2 with nonempty interior,
  gauge h and area A. Let Y be an integer, ell_Y(z)=Y z_1+z_2,
  b=max_{z in C}|ell_Y(z)| and r=(1,-Y). For H>=2 and rho in Z_2
  with rho=Y modulo 2^H, let S be the maximum of
  2^{v_2(z_1 rho+z_2)}/h(z) over primitive integer z whose exact valuation
  is less than H. Then 2b<=A h(r)<=4b and
  b/(1+b h(r)2^{1-H})<=S<=b. In particular
  S>=b(1-8b^2/(A 2^H)). The lower bound is attained or exceeded by
  a primitive integer vector with ell_Y(z)=2^{H-1}.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:28:47Z
---

# theory/g1_tower/L3192_integer_gain_saturation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3192_integer_gain_saturation/_proof|_proof]]: An integer evaluation line supplies primitive exact-bit directions approaching the complete real quotient width.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is complete at the stated scope; the finite checks are author evidence,
not an independent verification of the infinite argument.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|integer-carry sketch]] states how this result
changes the remaining primitive-height problem and what it does not prove.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/main.py
```

## Roadmap

The stated result is complete; no independent review is recorded.
