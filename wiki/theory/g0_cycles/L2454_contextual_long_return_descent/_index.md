---
name: theory/g0_cycles/L2454_contextual_long_return_descent
desc: "A complete context-dependent integer fold saves two exits per Q-preceded long return, with unbounded and varying run lengths."
tags: []
sources: []
id: L2454
statement: |
  Put P=(1,2), Q=(1,2,2), O=(1), and R_j=Q O P^j Q for j>=3.
  Let w present one primitive positive ordinary 3x+1 cycle and admit
  a complete cyclic parsing into P,Q and any R_j, where every R_j is
  preceded by Q or another R_i. If n>=1 returns occur and w has odd
  count K, exponent sum A and E exits, an integer fold with multiplier
  583 gives a positive ordinary target with the same K,A and at most
  E-2n presented exits. Its primitive root is nontrivial and has fewer
  exits than w. All run lengths may vary without an upper bound.
  Hence a least-exit positive countercycle cannot have this parsing.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:32:42Z
---

# theory/g0_cycles/L2454_contextual_long_return_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2454_contextual_long_return_descent/_proof|_proof]]: An unbounded compatible row family, exact three-block cyclic memory and a complete boundary-aware exit potential.

[[theory/g0_cycles/L2454_contextual_long_return_descent/evidence/_index|evidence/]]: Exact unbounded-loop identities, all cyclic grammar contexts and exit pairs, ordinary vertices and failed-extension controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
eight boundary states, a fixed interior P loop for every j>=3, the
whole cyclic context law and a complete finite exit certificate.
The [evidence](evidence/_index.md) replays all those identities on
ordinary open paths and complete rational controls.

Equivalently, this covers an O/P/Q coding where each O is preceded
by at least two consecutive Q blocks and followed by P^j Q, j>=3.
The source circle is used once. No exit comparison of repeated
presentations or minimum-rank replacement is needed.

This advances the Q-preceded unbounded-run supplier in the
[[research/g0_cycles/integral_return_folding/finite_memory_folds|whole
folding argument]]. It does not cover j=2, an O with only one preceding
Q, mixed defect species or arbitrary returns.

## Roadmap

The stated whole grammar has a strict descent. All-source coverage,
required to prove L526, remains open.
