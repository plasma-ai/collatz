---
name: theory/g0_cycles/L2781_denominator_six_literal_transport
desc: "Closed affine word dictionaries over Z[1/6] preserve the entire ordinary integer orbit."
tags: []
sources: []
id: L2781
statement: |
  Let a positive ordinary odd Collatz cycle be partitioned into positive
  exponent words u_i, and let v_i be positive exponent words of the same
  counts as u_i. Suppose affine maps H_i(x)=a_i*x+b_i, with a_i nonzero
  and a_i,b_i in Z[1/6], satisfy F_(v_i) H_i=H_(i+1) F_(u_i), cyclically,
  as identities, where F_e(x)=(3x+1)/2^e. If at least one image boundary
  is positive, the concatenated target is an entire positive literal
  integer cycle. Each source boundary is recovered by the decorated
  inverse H_i^(-1). For a nontrivial source the target is nontrivial and
  its primitive odd period is at most the original source period when
  the partition uses one primitive source traversal.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2781_denominator_six_literal_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2781_denominator_six_literal_transport/_proof|_proof]]: The intersection Z[1/6] with the literal full-return denominator proves integrality.

***

The integer-source hypothesis and the full return are both essential to
the denominator intersection. This lemma supplies integrality for the
[[theory/g0_cycles/L2782_terminal_four_maximum_descent/_index|maximum-decreasing return dictionary]]
and the separate
[[theory/g0_cycles/L2783_terminal_three_block_descent/_index|block-decreasing return dictionary]].
It does not supply a dictionary or its source coverage.

**Standing.** Author-recorded proof, tier 0. Read [_proof.md](_proof.md).
The shared [[research/g0_cycles/nonaffine_words/evidence/_index|exact evidence]]
checks the consuming dictionaries and changed-forcing controls; the
universal conclusion is the written algebraic argument.

## Roadmap

The stated conditional transport is complete at author standing. Uniform
source coverage remains the gap in the
[[research/g0_cycles/nonaffine_words/_index|descent sketch]].
