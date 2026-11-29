---
name: theory/g0_cycles/unit_support/L7897_equal_budget_block_graph
desc: |
  A finite ordinary-state graph decides every periodic concatenation of a fixed equal-budget block family; seeded unit families have at most one candidate per block.
tags: []
sources: []
id: L7897
statement: |
  Let U be a nonempty finite family of positive exponent words with common
  length L and sum E, for an odd multiplier m>=3 and odd offset q. Put
  X=2^E, Y=m^L, D=X-Y, and let C_u be the affine numerator of u.
  Suppose D is nonzero and q/D>0. Every boundary state of every positive
  ordinary periodic concatenation in U lies in the interval I between
  min_u(q C_u/D) and max_u(q C_u/D). For each u, its possible ordinary
  inputs in I form the residue class (X-q C_u)Y^(-1) modulo 2X.
  Adding x -> (Yx+q C_u)/X when this endpoint belongs to I gives a finite
  graph whose cycles are exactly the ordinary periodic concatenations in U.
  The graph has outdegree at most one. A primitive boundary cycle has at
  most as many vertices as the graph. In the unit-3 case, if the common
  budget is L=tk+B, E=tA+2B with t,B,k>=1 and 2^A>3^k, the length of I
  is less than 2X. Hence each block supplies at most one candidate input,
  and each primitive boundary cycle uses each block at most once.
status: proved
tier: 0
lean: Collatz.L7897.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/unit_support/L7897_equal_budget_block_graph

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_proof|_proof]]: Convex boundary weights, exact odd endpoint congruences and the seeded interval bound.

[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence/_index|evidence/]]: Exact ordinary equations, complete finite block graphs, modular controls and bounded counterexample tests for the block-rigidity arguments.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
all-length reduction. Exact finite controls do not imply a source-forced
cycle, and no independent verification is claimed. The declaration named
in the `lean:` field, `Collatz.L7897.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. Its residue-class clause reads "ordinary" as the
exact odd step with no sign condition on the states, the positive
endpoints entering through the graph's edges; with positivity built into
"ordinary" and `q<0` the clause fails (multiplier 5, offset -7, blocks
(1,1,1,4) and (3,1,2,1), input 3).

**How to verify.** Read the proof and run, from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence/main.py

The shared entry point also checks the counterexamples and finite domains
used by L7898, L7899 and the linked normalization analysis. It requires no
private paths or conditional S-unit theorem.

## Roadmap

The finite reduction is complete at author standing. Its role as a test,
rather than a supplier of new ordinary cycles, is explained in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/block_normalization|the block-normalization argument]].
