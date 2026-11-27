---
name: theory/g0_cycles/L2451_finite_memory_defect_descent
desc: "Finite memory folds descend complete Q O P Q grammars and mixtures of Q O Q with Q O P Q."
tags: []
sources: []
id: L2451
statement: |
  Put P=(1,2), Q=(1,2,2), O=(1). Let w present one primitive
  nontrivial positive ordinary 3x+1 odd cycle. Suppose either (a) w
  has a cyclic O/P/Q coding containing O, with each O preceded by Q
  and followed by P,Q, or (b) w has a complete cyclic parsing into
  P,Q,U=QOPQ,V=QOQ, with at least one U. Then w has an ordinary
  positive target with the same odd count K and exponent sum A.
  In (a) the target saves at least the number of O symbols in the
  specified coding; in (b) it saves at least three times the number
  of U blocks. An exit is an exponent at least two. The primitive
  target is nontrivial and has strictly fewer exits than w.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:43:58Z
---

# theory/g0_cycles/L2451_finite_memory_defect_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2451_finite_memory_defect_descent/_proof|_proof]]: Two complete finite state tables, cyclic synchronization, and boundary-aware exit saving with full-conductor transfer.

[[theory/g0_cycles/L2451_finite_memory_defect_descent/evidence/_index|evidence/]]: Exact state identities, complete cyclic saving certificates, literal windows and comparison-map controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete state tables, cyclic state assignment, and an exit-count
certificate on every allowed transition, including block boundaries.
The [evidence](evidence/_index.md) recomputes their affine identities
and checks literal ordinary windows and comparison cycles.

This closes the Q O P Q species in the
[[research/g0_cycles/integral_return_folding/finite_memory_folds|finite-memory
construction]]. No restriction on its P/Q continuation or number of
defects is imposed. The source parsing is a hypothesis: Q O P^j Q
with j>=2, arbitrary mixed species, and nonbinary sources remain outside
the statement. A least-exit countercycle cannot have either coding;
this is not an unconditional exclusion of every cycle with that coding.

## Roadmap

The two restricted descent statements have no remaining obligation at
author standing. The whole-source supplier for L526 remains open.
