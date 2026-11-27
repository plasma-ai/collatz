---
name: theory/g0_cycles/L2287_proper_support_exchange_trap
desc: "A rational Collatz circuit with norm above one is strictly minimal against every other triangle sharing any of its vertices."
tags: []
sources: []
id: L2287
statement: "For the primitive rational 3x+1 orbit of comparison.L2171 in the held context_words.json, using the canonical lowbit circuits defined in the proof, the triangle with ordered indices (258,250,247), heights (28,27,26), and coefficients (1,-3,2) has norm strictly between 1 and 5/4. Each of the 138168 other canonical triangles sharing at least one of these three indices has nonzero value and strictly larger norm. Every full two-prime pair passes, while a disjoint canonical triangle has norm below 1/3."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T22:19:00Z
---

# theory/g0_cycles/L2287_proper_support_exchange_trap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2287_proper_support_exchange_trap/_proof|_proof]]: A rational Collatz circuit with norm above one is strictly minimal against every other triangle sharing any of its vertices.

[[theory/g0_cycles/L2287_proper_support_exchange_trap/evidence/_index|evidence/]]: A rational Collatz circuit with norm above one is strictly minimal against every other triangle sharing any of its vertices.

***

This author-recorded finite obstruction rules out a nonincreasing circuit-norm
descent based on replacing one or two vertices while retaining at least one.
It includes plateau moves: the displayed triangle is a singleton plateau.
It does not refute global selection or a nonmonotone path. The complete
specification and exact checking reduction are in [_proof.md](_proof.md).

[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|The circuit analysis]]
retains the mixed-branch exchange identity and two other failed anchors.
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|The unrestricted selector]]
is itself refuted by closed sparse rational cycles. Neither rational
counterexample bears on positive integer Collatz.

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2287_proper_support_exchange_trap/evidence/main.py`.
The replay checks the whole replacement family with exact integers, reads
the held word assets and writes no files. Allow under a minute. It also
checks the minimum-state and minimum-pair anchor failures described in the
research page. This is author evidence, not an independent verification.

## Roadmap

The proper-support obstruction is complete. Global selection by pairs and
canonical triangles is refuted outright on closed sparse rational cycles.
