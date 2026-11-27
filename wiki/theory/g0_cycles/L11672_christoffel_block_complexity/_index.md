---
name: theory/g0_cycles/L11672_christoffel_block_complexity
desc: "An explicit logarithmic input forces one singleton multiplicity in every coprime two-block presentation of a long ordinary cycle."
tags: []
sources: []
id: L11672
statement: |
  Assume a nontrivial positive ordinary cycle has original primitive odd period K>=1636 and total A, and Lambda=A log 2-K log 3>=A^(-13.3). In every coprime positive two-block Christoffel presentation of that original word, with block lengths k_0,k_1 and multiplicities n_0,n_1, h=k_0+k_1 satisfies h>K log_3 2-13.3 log_3 A-log_3(4/3), and min(n_0,n_1)=1. Repeated presentations and the existence of a useful presentation are not asserted.
status: proved
tier: 0
depends_on: [L11671]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# theory/g0_cycles/L11672_christoffel_block_complexity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11672_christoffel_block_complexity/_proof|_proof]]: An explicit logarithmic input forces one singleton multiplicity in every coprime two-block presentation of a long ordinary cycle.

***

**Statement.** Assume a nontrivial positive ordinary cycle has original primitive odd period K>=1636 and total A, and Lambda=A log 2-K log 3>=A^(-13.3). In every coprime positive two-block Christoffel presentation of that original word, with block lengths k_0,k_1 and multiplicities n_0,n_1, h=k_0+k_1 satisfies h>K log_3 2-13.3 log_3 A-log_3(4/3), and min(n_0,n_1)=1. Repeated presentations and the existence of a useful presentation are not asserted.

**Standing.** Author-recorded proved statement, tier 0. The
[proof](_proof.md) gives the exact scope.
Any logarithmic estimate is an explicit hypothesis; no independent
review or Lean warrant is claimed.

**Dependency roles.** [[theory/g0_cycles/L11671_christoffel_conductor_transfer/_index|L11671 supplies the full-conductor transfer]].

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/_index|exact replay]] checks the stated finite
domains and induction constants, not the external logarithmic theorem.

## Roadmap

The stated result has no remaining proof obligation at its author
standing. The [[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|source-coverage sketch]] keeps its
limited consequence for L526 separate from the unrestricted supplier.
