---
name: theory/g1_tower/L3985_full_coefficient_content_test
desc: "Prime order gives an exact full-coefficient content test; top-rank deficiency is only necessary."
tags: []
sources: []
id: L3985
statement: |
  For the complete critical pencil D_(N,a) in the proof, fix a prime l
  not dividing six and let e be the order of lambda=3^32/2^40 modulo l.
  If e>=N then l does not divide its six-free coefficient content C6.
  If e<N, subtracting row c from each row c+me reduces the determinant
  modulo l to degree at most e; the exact coefficient formula is the subset
  expansion in the proof. Thus l|C6 requires rank[V;Delta]<N, where V
  is the e-row Vandermonde block and Delta consists of the head-difference
  rows defined there, but this condition is not sufficient. At a=1,N=18,
  l=5 the rank is 17 while det K(0)=2 modulo five.
status: proved
tier: 0
depends_on: [L3969]
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:27:10Z
---

# theory/g1_tower/L3985_full_coefficient_content_test

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3985_full_coefficient_content_test/_proof|_proof]]: Prime order gives an exact full-coefficient content test; top-rank deficiency is only necessary.

[[theory/g1_tower/L3985_full_coefficient_content_test/evidence/_index|evidence/]]: Rebuild the literal heads and all relevant primes through 200000 for N=4,6,10,18; normally seconds. --quick checks the exact mod-five counterexample only.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the
scope and remaining limitations. No independent review or solution of
L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete original heads]].

The [executable evidence](evidence/_index.md) checks the stated finite
instances; the quantified theorem follows from the written argument.

## Roadmap

The stated result has no open proof step. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs|source-arithmetic repairs]]
retain the separate cofinal content, specialized-value, and arbitrary-H1 gaps.
