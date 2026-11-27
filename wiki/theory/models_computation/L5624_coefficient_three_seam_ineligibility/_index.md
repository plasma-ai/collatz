---
name: theory/models_computation/L5624_coefficient_three_seam_ineligibility
title: "L5624: coefficient-three seam ineligibility"
desc: "The unit shift never has the required native return, and all integer shifts fail a specified exact finite eligibility test."
tags: []
sources: []
id: L5624
statement: "For integers n>=2 and a_1,...,a_n>=1, E=sum a_i, and D=2^E-3^n>0, the equation tD+1=2^b with 1<=b<a_n has no solution t=1. For every 2<=n<=10000 it has no positive integer solution t at all. The second conclusion uses the retained exact integer computation at E=bit_length(3^n) and an inequality excluding every larger E; no all-n result for t>1 is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:25:26Z
---

# L5624: coefficient-three seam ineligibility

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5624_coefficient_three_seam_ineligibility/_proof|_proof]]: Dyadic obstruction and exact finite eligibility range.

***

For integers n>=2 and a_1,...,a_n>=1, E=sum a_i, and D=2^E-3^n>0, the equation tD+1=2^b with 1<=b<a_n has no solution t=1. For every 2<=n<=10000 it has no positive integer solution t at all. The second conclusion uses the retained exact integer computation at E=bit_length(3^n) and an inequality excluding every larger E; no all-n result for t>1 is asserted.

**Standing.** Author-recorded tier 0. No independent review or Lean
verification is asserted. The proof and its qualifications are in
[[theory/models_computation/L5624_coefficient_three_seam_ineligibility/_proof|the argument for this statement]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

The shared evidence driver states its exact finite coverage. Its symbolic
checks support the written proofs; they do not replace a general-rank
argument or certify a solution of cycle exclusion.

## Roadmap

This scoped statement has no remaining author-proof obligation.
[[research/models_computation/arithmetic_frieze/seam_repairs|The related construction and failed repairs]]
explain the unresolved whole-cycle return and the limits of this result.
