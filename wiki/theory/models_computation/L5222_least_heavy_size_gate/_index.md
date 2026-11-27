---
name: theory/models_computation/L5222_least_heavy_size_gate
title: "L5222: the fixed least-heavy size gate fails"
desc: "The fixed least-heavy size gate fails; exact scope at author standing."
tags: []
sources: []
id: "L5222"
statement: "For every positive odd s and every positive integer cycle C of T_s with period p, odd count k, excess 2k-p>0 and minimum at least 25s, there is a positive integer cycle of the same literal map with positive excess and strictly smaller maximum."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:13:17Z
---

# L5222: the fixed least-heavy size gate fails

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5222_least_heavy_size_gate/_refutation|_refutation]]: The fixed least-heavy size gate fails.

***

**Standing.** Author-recorded tier 0. The
[[theory/models_computation/L5222_least_heavy_size_gate/_refutation|complete argument]] states the exact scope. No independent
verification or cycle-exclusion result is claimed.

The witness prevents a fixed offset-uniform size threshold of 25s from being used as a unit-source supplier.

[[research/models_computation/finite_binary_carry_surgery/size_gate_tests|The source-construction analysis]] explains which
selection step this result constrains and which repairs remain outside it.

## Verification

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The common entry point reconstructs all fixtures and declared finite
classes with exact integer or rational arithmetic. The helper
`evidence/util/source_transport_checks.py` under the linked research owner
contains the entry calls; its sibling modules contain the input formulas
and active checks. It reads no cached success output. Universal statements
are warranted here by the written argument, not by the finite tests.

## Roadmap

No obligation remains for the stated author-level result. Supplying a
smaller nonterminal integer cycle from an arbitrary complete unit source
is open and is not part of this claim.
