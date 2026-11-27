---
name: theory/g1_tower/L3193_balanced_capture_transport
desc: Balanced finite-lattice capture has a scale-invariant persistence condition and a separately charged release bound.
tags: []
sources: []
id: L3193
statement: |
  For an origin-symmetric convex polygon C with nonempty interior,
  gauge h and area A,
  rho in Z_2 and integer H>=1, set L_v={z in Z^2: z_1 rho+z_2=0 mod 2^v}
  and let S be the largest primitive exact-valuation gain for v<H.
  Either S>=sqrt(A 2^H)/sqrt(8), or there is a primitive u in L_H with
  h(u)<=sqrt(2^{H+1}/A), called a captured vector.
  For two such polygons, horizons H_1>H_0 and
  chi=max_{z!=0}h_1(z)/h_0(z), suppose u and v are captured at the
  respective levels. If u remains in L_{H_1} and u,v are independent,
  then chi^2 A_1/A_0>=2^{H_1-H_0}. If u is released with exact valuation
  V in [H_0,H_1), then S_1>=2^V/h_1(u)>=sqrt(A_0 2^{H_0})/(sqrt(2) chi).
  Always chi sqrt(A_1/A_0)>=1. Along a sequence of captured vectors
  and horizons tending to infinity, if chi_i^2 A_{i+1}/A_i<2^{H_{i+1}-H_i}
  at every sufficiently late transition and each old capture remains in the
  next lattice, then rho is rational.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:28:47Z
---

# theory/g1_tower/L3193_balanced_capture_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3193_balanced_capture_transport/_proof|_proof]]: Balanced finite-lattice capture has a scale-invariant persistence condition and a separately charged release bound.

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
