---
name: theory/models_computation/L5621_finite_frieze_literal_decoder_obstruction
title: "L5621: finite-frieze literal decoder obstruction"
desc: "The finite cyclic exchange inventory cannot contain the labels of a strictly smaller nonterminal 3x+1 cycle."
tags: []
sources: []
id: L5621
statement: "For a nonterminal positive odd integer 3x+1 cycle represented with n>=2 labels, no cycle of strictly smaller maximum can have all its odd labels among the numerical cluster variables of L5620. Nevertheless some mixed cluster of that pattern has maximum smaller than the original odd-cycle maximum."
status: proved
tier: 0
depends_on: ["L5620"]
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:25:26Z
---

# L5621: finite-frieze literal decoder obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5621_finite_frieze_literal_decoder_obstruction/_proof|_proof]]: Why a smaller cluster is not a smaller cycle.

***

For a nonterminal positive odd integer 3x+1 cycle represented with n>=2 labels, no cycle of strictly smaller maximum can have all its odd labels among the numerical cluster variables of L5620. Nevertheless some mixed cluster of that pattern has maximum smaller than the original odd-cycle maximum.

**Standing.** Author-recorded tier 0. No independent review or Lean
verification is asserted. The proof and its qualifications are in
[[theory/models_computation/L5621_finite_frieze_literal_decoder_obstruction/_proof|the argument for this statement]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

The shared evidence driver states its exact finite coverage. Its symbolic
checks support the written proofs; they do not replace a general-rank
argument or certify a solution of cycle exclusion.

## Roadmap

This scoped statement has no remaining author-proof obligation.
[[research/models_computation/arithmetic_frieze/embedding|The related construction and failed repairs]]
explain the unresolved whole-cycle return and the limits of this result.
**Dependency roles.** [[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_index|L5620 supplies the finite cyclic variables and terminal charts]].
