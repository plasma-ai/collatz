---
name: theory/models_computation/L5625_two_short_diamond_integral_obstruction
title: "L5625: two short-diamond integral obstruction"
desc: "Exact positive-integer Plucker inequalities refute the complete stated local incidence census for two literal prefixes."
tags: []
sources: []
id: L5625
statement: "Neither literal prefix 7->11->17 nor 11->17->13 can be encoded by two positive short Plucker diamonds with coefficient 3, opposite source label, two unit sides, and native divisors, where the second diamond uses the first output diagonal as a side. In rank 3 or 4, after common residual cores are contracted, take disjoint cores of size rank-2, allow zero, one or two new columns, all cyclic placements, and require every maximal minor positive integral. The enumerated 4352 compatible prescribed-value systems are refuted by exact interval consequences of short Plucker identities; the remaining prescriptions directly conflict. The claim concerns this local model only."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:25:26Z
---

# L5625: two short-diamond integral obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5625_two_short_diamond_integral_obstruction/_proof|_proof]]: Finite incidence reduction with unbounded integer intervals.

***

Neither literal prefix 7->11->17 nor 11->17->13 can be encoded by two positive short Plucker diamonds with coefficient 3, opposite source label, two unit sides, and native divisors, where the second diamond uses the first output diagonal as a side. In rank 3 or 4, after common residual cores are contracted, take disjoint cores of size rank-2, allow zero, one or two new columns, all cyclic placements, and require every maximal minor positive integral. The enumerated 4352 compatible prescribed-value systems are refuted by exact interval consequences of short Plucker identities; the remaining prescriptions directly conflict. The claim concerns this local model only.

**Standing.** Author-recorded tier 0. No independent review or Lean
verification is asserted. The proof and its qualifications are in
[[theory/models_computation/L5625_two_short_diamond_integral_obstruction/_proof|the argument for this statement]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

The shared evidence driver states its exact finite coverage. Its symbolic
checks support the written proofs; they do not replace a general-rank
argument or certify a solution of cycle exclusion.

## Roadmap

This scoped statement has no remaining author-proof obligation.
[[research/models_computation/arithmetic_frieze/geometric_tests|The related construction and failed repairs]]
explain the unresolved whole-cycle return and the limits of this result.
