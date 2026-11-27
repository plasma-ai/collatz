---
name: theory/g0_cycles/L11675_three_interval_pair_product
desc: "A literal native rotation word refutes divisibility by the product of pair commutators."
tags: []
sources: []
id: L11675
statement: |
  For every positive exponent word W obtained by a coprime three-interval rotation on B_0=(1,2), B_1=(2,1), B_2=(2,3), with counts and cuts as in L11673 and D(W)>0, gcd(D(W),C(W)) divides the product over i<j of C(B_j)D(B_i)-C(B_i)D(B_j).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# theory/g0_cycles/L11675_three_interval_pair_product

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11675_three_interval_pair_product/_refutation|_refutation]]: A literal native rotation word refutes divisibility by the product of pair commutators.

***

**Statement.** For every positive exponent word W obtained by a coprime three-interval rotation on B_0=(1,2), B_1=(2,1), B_2=(2,3), with counts and cuts as in L11673 and D(W)>0, gcd(D(W),C(W)) divides the product over i<j of C(B_j)D(B_i)-C(B_i)D(B_j).

**Standing.** Author-recorded refuted statement, tier 0. The
[refutation](_refutation.md) gives the exact scope.
Any logarithmic estimate is an explicit hypothesis; no independent
review or Lean warrant is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/_index|exact replay]] checks the stated finite
domains and induction constants, not the external logarithmic theorem.

## Roadmap

The stated result has no remaining proof obligation at its author
standing. The [[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|source-coverage sketch]] keeps its
limited consequence for L526 separate from the unrestricted supplier.
