---
name: theory/g0_cycles/L13131_signed_local_time_bounds
desc: "Weighted local time has different valid bounds for positive and negative forcing."
tags: []
sources: []
id: L13131
statement: |
  For a positive rational mx+1 cycle, with odd m>=3, let z=min x_i,
  Lambda=sum_i log(1+1/(m x_i)), and S=sum_i z/x_i. Then
  m z Lambda<=S<=(m z+1/2)Lambda. For a positive rational mx-1 cycle,
  z>1/m and Lambda=sum_i log(1-1/(m x_i))<0, one has
  (m z-1)|Lambda|<=S<=m z|Lambda|.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:00:13Z
---

# theory/g0_cycles/L13131_signed_local_time_bounds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13131_signed_local_time_bounds/_proof|_proof]]: Weighted local time has different valid bounds for positive and negative forcing.

***

**Statement.** For a positive rational mx+1 cycle, with odd m>=3, let z=min x_i,
Lambda=sum_i log(1+1/(m x_i)), and S=sum_i z/x_i. Then
m z Lambda<=S<=(m z+1/2)Lambda. For a positive rational mx-1 cycle,
z>1/m and Lambda=sum_i log(1-1/(m x_i))<0, one has
(m z-1)|Lambda|<=S<=m z|Lambda|.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [proof](_proof.md) gives the argument and its scope.
The [[research/g0_cycles/nonaffine_words/source_selection/continuation/_index|source-selection sketch]] keeps ordinary source coverage open.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/main.py`
from the repository root. The [[research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/_index|evidence account]] states the exact finite domains and limitations. Computation does not prove L526.

## Roadmap

The stated conditional construction or theorem has no remaining obligation at author standing. Its use to exclude every ordinary source remains open.
