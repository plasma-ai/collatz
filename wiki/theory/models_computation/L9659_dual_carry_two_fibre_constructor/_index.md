---
name: theory/models_computation/L9659_dual_carry_two_fibre_constructor
desc: "Cyclic dual carries construct a costed nonzero band of size D-g and an exact zero fibre of size g."
tags: []
sources: []
id: L9659
statement: |
  For every complete positive rational 3x+1 source with original
  D=2^A-3^K>0, put g=gcd(D,rho_0), m=min e_i, E=max e_i,
  and B=ceil(K/2). There are D explicitly constructed distinct integer
  vectors on the rotations, each with even coefficient sum, support at
  most K, mass less than (sum 2^e_i+3K)/2+B(2^m+3), and height less
  than (2^E+3)/2+B max(2^m,3). Exactly g have image zero and exactly
  D-g have literal image of magnitude strictly between zero and one.
  The latter images have D/g-1 distinct values, each of multiplicity g.
  The parameter r=1 gives a nonzero image if and only if g<D. The odd
  parity version sends the colliding classes to image -1. For the word
  (1,2)^n with final exponent 2+t, if D>20(2^t-1), r=1 gives image
  20(2^t-1)/D with mass at most 11n-3, height at most 3n+2 and
  support at most 2n. This applies to the fixed source of L9654.
status: proved
tier: 0
depends_on: [L9654]
created: 2026-10-28T17:15:00Z
updated: 2026-10-28T17:31:56Z
---

# theory/models_computation/L9659_dual_carry_two_fibre_constructor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9659_dual_carry_two_fibre_constructor/_proof|_proof]]: Source-coupled carry recurrence, exact fibre subtraction, finite literal costs and the integral collision.

***

The [proof](_proof.md) gives the actual coefficient vectors, their word
costs, the exact zero and nonzero fibres, and parameterized source tests.
The [[theory/models_computation/L9654_odd_triple_shadow_counterexample/_index|fixed dilute source]] supplies only the certified conductor
bound used in its explicit large-word corollary.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact replay]] reconstructs literal
numerators, coefficients, parity and costs from the unchanged exponent
words; it enumerates complete residue classes on the small controls.
The general fibre count and growing-word bounds rest on the written
proof, not on finite enumeration. No independent verification is claimed.

## Roadmap

This supplies the requested finite two-fibre construction. It does not
prove that the nonzero fibre is present on an ordinary source: there
g=D and every constructed even image is zero. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|residual sketch]] retains that target-equivalent gap.
