---
name: theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/evidence
desc: "The L1141 entry point reruns the exact large-K tail comparisons, every small-K window test, and all ten exceptional necklaces."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T15:33:02Z
---

# theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/evidence

[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_index|..]]

[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/evidence/main.py|main.py]]: ...

***

`main.py` executes the `window` section of the
[[research/g0_cycles/integer_root_arithmetic/evidence/_index|shared checker]],
with identical default and `--quick` coverage. It verifies the finite
obligations in the proof by exact arithmetic. It does not verify the
source irrationality measure, whose qualification is inherited on the card.
