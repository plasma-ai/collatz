---
name: theory/models_computation/L5620_cyclic_arithmetic_lp_embedding
title: "L5620: finite cyclic arithmetic LP embedding"
desc: "An explicit finite mutation pattern embeds every literal positive integer cycle without rescaling its labels."
tags: []
sources: []
id: L5620
statement: "For n>=2, the LP seed over Z[m] with independent X_i and exchange polynomials m X_(i-1)+1 has exactly the variables X_i, Y_i=(m X_(i-1)+1)/X_i and D=product Y_i-m^n. Its unordered clusters are the 2^n-1 proper mixed X/Y sets and the n sets containing D and every Y except one. Every positive integer literal mx+1 cycle with m>=3 odd specializes this pattern to positive integers."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:25:26Z
---

# L5620: finite cyclic arithmetic LP embedding

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_proof|_proof]]: Explicit cyclic LP pattern.

***

For n>=2, the LP seed over Z[m] with independent X_i and exchange polynomials m X_(i-1)+1 has exactly the variables X_i, Y_i=(m X_(i-1)+1)/X_i and D=product Y_i-m^n. Its unordered clusters are the 2^n-1 proper mixed X/Y sets and the n sets containing D and every Y except one. Every positive integer literal mx+1 cycle with m>=3 odd specializes this pattern to positive integers.

**Standing.** Author-recorded tier 0. No independent review or Lean
verification is asserted. The proof and its qualifications are in
[[theory/models_computation/L5620_cyclic_arithmetic_lp_embedding/_proof|the argument for this statement]].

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
