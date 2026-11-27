---
name: theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound
title: "A phase bound for every inverse path in the signed 17 basin"
desc: "An exact floor-log potential proves 7E>=4k for every native inverse path from 17 under the shortcut 3x-1 map."
tags: []
sources: []
id: L8232
statement: >-
  Let S(p)=p/2 for even positive integers and S(p)=(3p-1)/2 for odd positive integers. If S^l(p)=17 and the specified length-l native word has k odd letters and E even letters, then 7E>=4k. More precisely, F(p)-27<=7E-4k for F(p)=floor(4 log_(3/2)(p-1)), and p>=17. Equality in 7E>=4k is attained by repetitions of the 17-cycle. This statement concerns the basin of 17 and makes no universal convergence claim for S.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# A phase bound for every inverse path in the signed 17 basin

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_proof|_proof]]: Proof of L8232, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Scope.** The finite exception p=18 is excluded by its actual orbit into the 5-cycle. The auxiliary signed map retains all those cycles; this is not a positive Collatz ranking function.

**Consumer.** [[research/models_computation/relational_induction/_index|The relational induction sketch]]
uses this result at its stated scope and leaves complete positive coverage open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

[[research/models_computation/relational_induction/evidence/_index|The shared exact evidence]]
states its finite domains and distinguishes calibration from the universal
arguments. L8235 additionally uses its exhaustive finite source check as part
of the proof.

## Roadmap

The stated result is complete at author standing. Its broader consumer still
needs a source-priced trace condition across arbitrary later meetings.
