---
name: theory/g0_cycles/L13130_fixed_count_mechanical_minimax
desc: "Mechanical words uniquely minimize fixed-count maximum, but their conductor blocks ordinary target admission."
tags: []
sources: []
id: L13130
statement: |
  Fix integers A>=K>=1 with D=2^A-3^K>0. Among all positive exponent words
  of counts (K,A), max_i C_i/D is uniquely minimized up to rotation by
  w_t=floor(A(t+1)/K)-floor(At/K). Its ordinary conductor is
  D_0=2^(A/h)-3^(K/h), h=gcd(K,A). If log2(3)<A/K<2 then D_0>1.
  Consequently, for an ordinary source with the same counts, any integer
  identity q C(w)=sum_i n_i C_i forces D_0|q.
status: proved
tier: 0
depends_on: ["L11671"]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:00:13Z
---

# theory/g0_cycles/L13130_fixed_count_mechanical_minimax

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_proof|_proof]]: Mechanical words uniquely minimize fixed-count maximum, but their conductor blocks ordinary target admission.

***

**Statement.** Fix integers A>=K>=1 with D=2^A-3^K>0. Among all positive exponent words
of counts (K,A), max_i C_i/D is uniquely minimized up to rotation by
w_t=floor(A(t+1)/K)-floor(At/K). Its ordinary conductor is
D_0=2^(A/h)-3^(K/h), h=gcd(K,A). If log2(3)<A/K<2 then D_0>1.
Consequently, for an ordinary source with the same counts, any integer
identity q C(w)=sum_i n_i C_i forces D_0|q.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) gives the argument and its scope.
The [[research/g0_cycles/nonaffine_words/source_selection/continuation/_index|source-selection sketch]] keeps ordinary source coverage open.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/main.py`
from the repository root. The [[research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/_index|evidence account]] states the exact finite domains and limitations. Computation does not prove L526.

## Roadmap

The stated conditional construction or theorem has no remaining obligation at author standing. Its use to exclude every ordinary source remains open.
