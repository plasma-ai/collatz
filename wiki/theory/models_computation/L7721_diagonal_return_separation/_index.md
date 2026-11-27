---
name: theory/models_computation/L7721_diagonal_return_separation
title: "Diagonal returns force eighteen comparison states"
desc: "Every deterministic synchronous recognizer, on canonical least-significant-first positive binary words with right padding, of an irreflexive transitive relation containing every halted shortcut Collatz edge has at least eighteen states."
tags: []
sources: []
id: "L7721"
statement: "Every deterministic synchronous recognizer, on canonical least-significant-first positive binary words with right padding, of an irreflexive transitive relation containing every halted shortcut Collatz edge has at least eighteen states. Equal diagonal states transfer same-positive-top relations, and opposed literal returns, including common-suffix reductions, force distinct diagonal states."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Diagonal returns force eighteen comparison states

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7721_diagonal_return_separation/_proof|_proof]]: Author-recorded argument with its exact domain, guards and limitations.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent examination or formal verification is claimed.



**Evidence.** [[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/_index|The shared exact replay]] checks the retained finite
witnesses and controls. It does not independently certify a general theorem.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|The all-input comparison construction]] remains open; this result
does not settle the Collatz conjecture.
