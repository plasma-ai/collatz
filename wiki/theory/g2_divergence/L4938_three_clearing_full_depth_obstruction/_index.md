---
name: theory/g2_divergence/L4938_three_clearing_full_depth_obstruction
title: "Three paid clearings do not bound complete source depth"
desc: "A fixed input head and the unchanged stripped source preserve three carry guards and the original forward floor, while complete source depths at those cuts are unbounded."
tags: []
sources: []
id: L4938
statement: |
  For I=110,J=101 fix input head I^18 J I J^5 I^7 J^11 and
  its stripped original m+1=(n+5)/2^19. Put
  c=7788447539858722932666612446134272. For every L>=32 choose
  positive odd v congruent to (c+3^71)2^(-111-L) modulo 3^72,
  M=(2^(111+L)v-c)/3^71, Z=2^19 M-4, m=M-1,n=Z-1.
  These are positive ordinary integers with n divisible by three,
  J9(m)<J9(n), and J9(T^t n)>=J9(n) for 0<=t<=129.
  The same source has three literal clearings at source clocks
  s_c=44,66,97, all with |rho|<1/32, and rho tends to zero as L
  tends to infinity. Its clock-111 shifted value is 2^L v, hence
  D(T^s_c m)>=3L-2(111-s_c). Thus no cofactor-independent full-D
  bound follows from these three guards and this finite original floor.
  For the six specified least-odd-cofactor samples L=32,64,128,256,512,1024,
  the complete initial input D equals six. That input-depth statement is
  finite, not uniform in L; no complete-minimum or cofinal-H2 claim is refuted.
status: proved
tier: 0
depends_on: ["L4936", "L4937"]
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:27:52Z
---

# Three paid clearings do not bound complete source depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4938_three_clearing_full_depth_obstruction/_proof|_proof]]: A fixed input head and the unchanged stripped source preserve three carry guards and the original forward floor, while complete source depths at those cuts are unbounded.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or formalization is claimed. Its conclusions have exactly the
conditional and finite scope in the statement. L528 remains open.

**Dependency roles.** [[theory/g2_divergence/L4936_first_run_paid_sources/_index|L4936]] supplies the fixed paid source and literal first-run guards; [[theory/g2_divergence/L4937_state_dependent_original_run_clearing/_index|L4937]] supplies the exact retained-source recurrence and clearing price.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/run_clearing/evidence/_index|exact evidence and its declared domains]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py
```

## Roadmap

[[research/g2_original_source_carry/run_clearing/_index|The current original-source sketch]]
keeps arbitrary-H2 acquisition and cofinal complete source depth separate.
The stated proposition has no missing proof step; neither those open inputs
nor the global target is claimed here.
