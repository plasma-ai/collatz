---
name: theory/g0_cycles/L8574_one_drop_shifted_bound
desc: "An exact positive rational source refutes the shifted ternary bound seven."
tags: []
sources: []
id: "L8574"
statement: "For every literal source in the one-drop upper-convergent law and every label i, v3(x_i+1)<=7."
status: "refuted"
tier: 0
depends_on: ["L8569"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8574_one_drop_shifted_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8574_one_drop_shifted_bound/_refutation|_refutation]]: An exact positive rational source refutes the shifted ternary bound seven.

***

For every literal source in the one-drop upper-convergent law and every label i, v3(x_i+1)<=7.

[[theory/g0_cycles/L8574_one_drop_shifted_bound/_refutation|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]].
