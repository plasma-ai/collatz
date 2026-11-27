---
name: theory/spine_potential/L1548_optimal_prefix_carry_counterexample
desc: A globally optimal inverse clock has an exact normalized additive carry greater than four.
tags: []
sources: []
id: L1548
statement: |
  For the shortcut 3x+1 map, the source 28923 reaches 171584
  in 64 steps with 42 odd inputs and clock A=3^42/2^64.
  Every nonempty prefix of this word has clock greater than one.
  Among all positive integer sources and all hitting times of 171584,
  A is a maximum clock; equivalently V(171584)=2^64/3^42 in L1543.
  Its normalized additive carry is
  171584/A-28923=440712492647739077837/109418989131512359209>4.
  Thus a universal bound four for globally optimal finite-prefix
  normalized carry is false. No infinite divergent source is asserted.
status: proved
tier: 0
depends_on: [L1543]
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:27:29Z
---

# theory/spine_potential/L1548_optimal_prefix_carry_counterexample

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1548_optimal_prefix_carry_counterexample/_proof|_proof]]: Complete author argument with exact integer guards and stated scope.

***

The optimum is certified over every possible positive source, using
the finite source cutoff and contracting eventual cycles. The statement
is not an unbounded search extrapolation.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
