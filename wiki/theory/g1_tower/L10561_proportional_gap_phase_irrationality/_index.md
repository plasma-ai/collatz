---
name: theory/g1_tower/L10561_proportional_gap_phase_irrationality
desc: "The actual scalar shape criterion is equivalent to bank irrationality, conditional on the retained source and content estimates."
tags: []
sources: []
id: L10561
statement: "Assume the source, original quotient metric and scalar content estimates of L10557 and L10558, including their stated fixed-base gcd premises. For a=3, eta=1, and the actual safe scalar lattices H_h for h>=6, the assertion of L10560 is equivalent to irrationality of the compatible dyadic bank rho of d_i=10+i, g_i=ceil(3(11+i)/10). Equivalently, the expanded phase rectangle with delta=1/5 is empty for infinitely many h. No irrationality assertion, positive-integer converse, or cofinal source-covering estimate is concluded."
status: proved
tier: 0
depends_on:
- L10557
- L10558
created: 2026-10-29T04:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L10561_proportional_gap_phase_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_proof|_proof]]: The actual scalar shape criterion is equivalent to bank irrationality, conditional on the retained source and content estimates.

***

**Standing.** Author-recorded conditional auxiliary argument, tier 0.
The fixed-tape target remains open. No independent verification or strict
keystone ruling is claimed.

[[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_proof|The proof]] states every consumed estimate, the original-bank
consumer, the controls and the unresolved conclusion.

## How to verify

Read the proof and its explicit premises. The finite instances and retained
integer witnesses are checked by:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --phase-polynomial-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] gives the exact domains,
arithmetic, witness provenance and reduced mode. Finite checks establish no
cofinal estimate. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/polynomial_descent|The research sketch]]
keeps scalar escape and its complete price as a joint open obligation.

## Roadmap

The stated conditional equivalence with bank irrationality is closed at author standing (tier 0; no independent review or Lean formalization). Establishing scalar escape with its complete price for the fixed proportional-gap tape in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/polynomial_descent|the polynomial-descent sketch]] remains open.
