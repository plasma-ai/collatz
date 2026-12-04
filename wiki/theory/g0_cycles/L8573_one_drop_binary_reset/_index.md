---
name: theory/g0_cycles/L8573_one_drop_binary_reset
desc: "A width-independent binary tail for nonaligned original canonical forms."
tags: []
sources: []
id: "L8573"
statement: "On the one-drop law, a fixed original canonical recipe or primitive ordinary pair has probability at most C*2^(-r/131072) of realization with T!=0, beta!=0 and v2(DT)>=r, for sufficiently large periods and 2^24<=r<=k. The bound has no coefficient-width subtraction. The nonaligned hypothesis is not removed from the short-support case."
status: "proved"
tier: 0
depends_on: ["L8569", "L8572"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8573_one_drop_binary_reset

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8573_one_drop_binary_reset/_proof|_proof]]: A width-independent binary tail for nonaligned original canonical forms.

***

On the one-drop law, a fixed original canonical recipe or primitive ordinary pair has probability at most C*2^(-r/131072) of realization with T!=0, beta!=0 and v2(DT)>=r, for sufficiently large periods and 2^24<=r<=k. The bound has no coefficient-width subtraction. The nonaligned hypothesis is not removed from the short-support case.

[[theory/g0_cycles/L8573_one_drop_binary_reset/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]]; [[theory/g0_cycles/L8572_one_drop_local_prime_tails/_index|L8572 supplies single-prime local tails and local small-norm projection]].
