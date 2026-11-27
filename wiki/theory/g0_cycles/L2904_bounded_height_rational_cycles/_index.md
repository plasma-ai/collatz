---
name: theory/g0_cycles/L2904_bounded_height_rational_cycles
desc: "Primitive positive rational cycles with nonconstant half height at most three, integral oriented differences, and unbounded minimum, in a provably nonintegral subfamily."
tags: []
sources: []
id: L2904
statement: |
  There is a family of primitive positive rational cycles for the accelerated
  3x+1 map whose minimum tends to infinity and whose reduced denominator
  is greater than one. Each has even odd-step period K=2t and even total
  exponent 2a. For its actual half pairing put h_i=sum_(j=0)^(t-1)e_(i+j)-a,
  and U_i=x_i-2^h_i*x_(i+t) when h_i>=0, otherwise
  U_i=x_(i+t)-2^(-h_i)*x_i. Every U_i is an integer, abs(h_i)<=3,
  and the absolute half height is nonconstant. Every rational phase is
  odd in the 2-adic sense and has the displayed exact exponent valuation.
  The family is obtained from odd numbers of the two paired blocks in
  L2903: k copies of A followed by l copies of B with k,l>0,
  k+l odd, and (531441/131072)^k*(59049/65536)^l<1.
  A fixed pair of arithmetic progressions in k,l selects the asserted
  nonintegral unbounded-minimum subfamily.
status: proved
tier: 0
depends_on: [L2903]
created: 2026-10-26T08:54:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2904_bounded_height_rational_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2904_bounded_height_rational_cycles/_proof|_proof]]: Two-run affine fixed points, intrinsic small-seed primitivity and an irrational-rotation construction in nonintegral congruence classes.

***

**Dependency role.**
[[theory/g0_cycles/L2903_expanding_small_seed_returns/_index|L2903 supplies the two literal paired blocks]],
their integral differences and their absence of intermediate small seeds.
The [proof](_proof.md) supplies rational closure, primitivity, the large-minimum
limit and an unconditional modular exclusion of integers on a subfamily.

**Standing.** Author-recorded proof, tier 0. No independent examination or
claim of a positive integer countercycle. This proof uses no transcendence
estimate and does not claim that every two-run fixed point is nonintegral.

**Verification.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/small_seed_return_composition/evidence/main.py`.
The [[research/g0_cycles/small_seed_return_composition/evidence/_index|shared exact evidence]]
replays the 304-, 588- and 912-letter examples and the modular obstruction.
The infinite family is justified by the written proof, not those examples.

## Roadmap

Large real phases, bounded nonconstant height, exact rational parities and
integral differences do not together replace ordinary source integrality in
the [[research/g0_cycles/small_seed_return_composition/_index|closed-return argument]].
The remaining whole-cycle target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
