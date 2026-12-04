---
name: theory/g0_cycles/L8580_one_drop_equal_unit_gaps
desc: "Equal-unit matched-top gap decay at the larger branch threshold J/8."
tags: []
sources: []
id: "L8580"
statement: "On the one-drop law, consider genuine three-height canonical forms with a common unique highest actual label of height J, equal oriented top coefficients, and equal actual signed normalizing units u. With V=-log2|u|<=J/8, the probability of no strict original member together with a distinct close norm gap in this class is at most C*sum_(J>=b0)(J+1)^12*2^(-cJ), for sufficiently large deterministic minimum height b0. The lower-width divisor exception is included. No global ternary-tail transfer or total-gap conclusion is asserted."
status: "proved"
tier: 0
depends_on: ["L8569", "L8570", "L8571", "L8572", "L8573", "L8564"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8580_one_drop_equal_unit_gaps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8580_one_drop_equal_unit_gaps/_proof|_proof]]: Equal-unit matched-top gap decay at the larger branch threshold J/8.

***

On the one-drop law, consider genuine three-height canonical forms with a common unique highest actual label of height J, equal oriented top coefficients, and equal actual signed normalizing units u. With V=-log2|u|<=J/8, the probability of no strict original member together with a distinct close norm gap in this class is at most C*sum_(J>=b0)(J+1)^12*2^(-cJ), for sufficiently large deterministic minimum height b0. The lower-width divisor exception is included. No global ternary-tail transfer or total-gap conclusion is asserted.

[[theory/g0_cycles/L8580_one_drop_equal_unit_gaps/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]]; [[theory/g0_cycles/L8570_normalized_primitive_gluing/_index|L8570 supplies primitive gluing with actual normalizers]]; [[theory/g0_cycles/L8571_repunit_quotient_classification/_index|L8571 supplies the complete repunit quotient classification]]; [[theory/g0_cycles/L8572_one_drop_local_prime_tails/_index|L8572 supplies single-prime local tails and local small-norm projection]]; [[theory/g0_cycles/L8573_one_drop_binary_reset/_index|L8573 supplies the nonaligned binary reset estimate]]; [[theory/g0_cycles/L8564_matched_top_gap_decay/_index|L8564 supplies the deterministic same-pattern matched-top calculation on one climbing interval, without its PS probability conclusion]].
