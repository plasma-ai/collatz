---
name: theory/models_computation/L13125_additive_native_digit_rank_obstruction
desc: "An exact 65-edge certificate excludes every nonconstant globally bounded-below additive base-72 digit score that is eventually nonincreasing on native edges."
tags: []
sources: []
id: L13125
statement: |
  Let N_d(G) count digit d in the canonical base-72 representation
  of a positive integer G, and let V(G)=b+sum_(d=0)^71 w_d N_d(G)
  for real b,w_d. If V is bounded below on all positive integers
  and is nonincreasing on every positive binary native edge
  8H=9G+e, e in {0,1}, above a fixed source threshold, then every
  w_d is zero. The same conclusion holds if monotonicity is required
  only for those edges admitting any prescribed finite numbers of
  positive native past and future steps. The conclusion concerns
  this additive score only, not arbitrary native termination methods.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# theory/models_computation/L13125_additive_native_digit_rank_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13125_additive_native_digit_rank_obstruction/_proof|_proof]]: A positive integer combination of native digit-count differences, preserved by arbitrary padding, forces every admissible additive weight to vanish.

***

**Standing.** Author-recorded proof, tier 0. There is no independent
verification or Lean proof. The [complete argument](_proof.md) establishes
only the stated conditional construction or obstruction; E9 and Collatz
boundedness remain open.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The source-qualified sketch identifies the missing arithmetic coverage and complete continuation inputs]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/_index|The exact evidence retains the finite witnesses and recomputes their obligations]].

## How to verify

Read the statement and proof, then run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

## Roadmap

The stated result is proved at author scope. Its application to universal
native exclusion requires the separate coverage or continuation input
identified in the research sketch.
