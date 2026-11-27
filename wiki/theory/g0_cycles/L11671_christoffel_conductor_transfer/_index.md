---
name: theory/g0_cycles/L11671_christoffel_conductor_transfer
desc: "Two-block Christoffel arrangements transfer every common conductor factor into a fixed commutator."
tags: []
sources: []
id: L11671
statement: |
  For odd m>=3 and nonempty positive exponent blocks B_0,B_1, put C_b=C_m(B_b), D_b=2^a_b-m^k_b and Delta=C_1 D_0-C_0 D_1. Every arrangement obeys D_0 C_m(W)=C_0 D(W)+Delta T_1, with T_1 the literal weighted type-one block sum. If positive multiplicities n_0,n_1 are coprime and W is their Christoffel arrangement, then gcd(abs(D(W)),C_m(W)) divides Delta. For the one-letter blocks (e),(e+1), e>=1, this gcd is 1. No source coverage or rank decrease is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# theory/g0_cycles/L11671_christoffel_conductor_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11671_christoffel_conductor_transfer/_proof|_proof]]: Two-block Christoffel arrangements transfer every common conductor factor into a fixed commutator.

***

**Statement.** For odd m>=3 and nonempty positive exponent blocks B_0,B_1, put C_b=C_m(B_b), D_b=2^a_b-m^k_b and Delta=C_1 D_0-C_0 D_1. Every arrangement obeys D_0 C_m(W)=C_0 D(W)+Delta T_1, with T_1 the literal weighted type-one block sum. If positive multiplicities n_0,n_1 are coprime and W is their Christoffel arrangement, then gcd(abs(D(W)),C_m(W)) divides Delta. For the one-letter blocks (e),(e+1), e>=1, this gcd is 1. No source coverage or rank decrease is asserted.

**Standing.** Author-recorded proved statement, tier 0. The
[proof](_proof.md) gives the exact scope.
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
