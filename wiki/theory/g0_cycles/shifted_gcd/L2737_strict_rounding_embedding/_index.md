---
name: theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding
title: "L2737: Strict rounding graph and ordinary-prefix embedding"
desc: "L2737: Strict rounding graph and ordinary-prefix embedding."
tags: []
sources: []
id: L2737
statement: "Define a graph on positive ordinary integers u by the edge u->3u/2 for even u, and, for odd u and e>=3, by u->v=ceil(3u/2^e) whenever 0<2^e v-3u<2^(e-1)-1. Every counterexample to L2730 embeds as a closed path in this graph through the shared integers U_i of L2731. For odd u, write n=2u-1 and 3n+1=2^f m with m odd; its successors are exactly nprime=floor(m/2^j)>0 odd, j>=1, with e=f+j and v=(nprime+1)/2. The terminal odd-u vertices are exactly u=(2^(2a+1)+1)/3 for a>=0."
status: proved
tier: 0
depends_on: [L2731]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2737: Strict rounding graph and ordinary-prefix embedding

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding/_proof|_proof]]: Author-recorded argument for L2737, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the ordinary integers and a common ratio d/M<1 for a hypothetical counterexample]]. The [proof](_proof.md) drops the requirement that the ratio be the same at every phase, so graph acyclicity is a stronger sufficient problem. A graph cycle alone would not refute the target.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
