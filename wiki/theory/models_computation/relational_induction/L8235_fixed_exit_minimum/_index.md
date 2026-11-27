---
name: theory/models_computation/relational_induction/L8235_fixed_exit_minimum
title: "The recharge exit 32788 has no positive ancestor below 27291"
desc: "An exhaustive check of all smaller positive sources proves a fixed-exit obstruction; one later step admits the smaller donor 10929."
tags: []
sources: []
id: L8235
statement: >-
  For the shortcut 3x+1 map, T^14(27291)=32788 along the native word OOE OOOOEOOOEEE. No integer h with 1<=h<27291 has T^j(h)=32788 for any j>=0. Nevertheless T(32788)=T(10929)=16394 and 10929<27291. Hence a smaller-source rule restricted to this fixed exit cannot cover every member of the recharge family, although a later meeting repairs this instance.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# The recharge exit 32788 has no positive ancestor below 27291

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8235_fixed_exit_minimum/_proof|_proof]]: Proof of L8235, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Scope.** The finite check exhausts the smaller sources and follows each to a verified tail; it does not cut off the length of a possible incoming word. It says nothing against a fixed-exit theorem restricted to other parameter ranges.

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
