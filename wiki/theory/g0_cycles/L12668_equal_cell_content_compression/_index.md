---
name: theory/g0_cycles/L12668_equal_cell_content_compression
desc: "An admitted equal-cell block-content average with coprime denominator gives a shorter literal binary cycle."
tags: []
sources: []
id: L12668
statement: |
  Suppose a primitive ordinary positive binary cycle wholly above one
  has exponent word w_0...w_(r-1), r>=2, where every block has length n
  and total a. Put delta=2^a-3^n. Suppose a binary word v of length n
  and total a satisfies sum rho(w_i)=r rho(v), and gcd(r,delta)=1.
  Then the average Y of the r block-boundary states is an odd positive
  integer greater than one, and its literal ordinary Syracuse trajectory
  has word v and returns to Y. Its primitive period is at most n<rn.
  Thus a least-period nontrivial ordinary binary cycle cannot have such
  a partition. The coprimality condition is automatic when r is a power
  of two.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12668_equal_cell_content_compression

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12668_equal_cell_content_compression/_proof|_proof]]: An admitted equal-cell block-content average with coprime denominator gives a shorter literal binary cycle. Argument and exact scope.

***

Author-recorded, tier 0. This is a conditional consumer; no assertion
that any ordinary source supplies the partition or content equality is
made. The retained native four-way example tests its literal construction.

The [_proof.md](_proof.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The consumer is complete. A supplier from an arbitrary ordinary source,
including sources with coprime length and total, remains open in the
[[research/g0_cycles/normalized_quotient_coupling/transport|transport sketch]].
