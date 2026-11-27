---
name: theory/g1_tower/L12376_literal_filtered_quotient_witness
desc: A complete grade-20 quotient at the original seed 65534 attains the exact integer-margin ceiling after image content reduction.
tags: []
sources: []
id: L12376
statement: |
  For the complete literal source from x0=65534, C=65535, through N=37
  odd steps, there is an integral grade-20 contact W=(Q,R) with full
  coefficient gcd 1 and coefficient l1 norm below 2^50. Its original image
  3^20(Q(2/3),R(2/3)) has gcd 12 and primitive image
  (1152950917712642919,-774666383730277529). The primitive value at C
  is 2^76, its coefficient l1 height has bit length 61, and its margin is 15.
  The rooted lift (3z-2)W is a combination of an integral basis of the full
  grade-21 actual-root lattice with coefficients
  (-39963,-52882,61428,35907,14075), whose l1 norm is 204255; each basis
  pair has coefficient norm below 2^36. Margin 15 is the largest possible
  integer value of v2(aC+b)-bit_length(|a|+|b|) for any primitive integer
  affine form with nonzero value at this C. No optimal polynomial lift or
  cofinal H1 bound is asserted.
status: proved
tier: 0
depends_on: [L12373]
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12376_literal_filtered_quotient_witness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12376_literal_filtered_quotient_witness/_proof|_proof]]: A complete grade-20 quotient at the original seed 65534 attains the exact integer-margin ceiling after image content reduction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite evidence support the stated scope. No independent examination or
whole-L527 conclusion is claimed.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|declared exact evidence coverage]]. From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py`.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|The direct-quotient sketch]] explains
how this result affects the selected nonroot-value construction.

## Roadmap

The finite witness and its primitive-image ceiling are closed. A cofinal construction on every hypothetical positive integer H1 source remains open.

**Dependency roles.** [[theory/g1_tower/L12373_useful_root_quotient/_index|L12373 identifies the integral root-cancellation quotient used by this witness]].
