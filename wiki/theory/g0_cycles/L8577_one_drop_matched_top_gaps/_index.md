---
name: theory/g0_cycles/L8577_one_drop_matched_top_gaps
desc: "Low-branch matched-top close gaps are rare jointly with absence of original strict members."
tags: []
sources: []
id: "L8577"
statement: "On the one-drop law, consider two genuine three-height original canonical forms with a common unique highest actual label of height J, whose actual signed normalized coefficients at that label cancel. Restrict both actual branches V_i=v2(DT_i)+log2(3)*v3(DT_i) to V_i<=J/16. The probability of the intersection of no strict original member and existence of a distinct norm gap below two in this class tends to zero as the deterministic minimum-height bound tends to infinity. Unequal normalizers and lower widths, the Q=1 divisor family and formal zero lower pencils are included. The zero-pencil projection is counted once per lower recipe, uniformly over all top completions. High branches and nonshared-top cancellations are outside the statement."
status: "proved"
tier: 0
depends_on: ["L8569", "L8570", "L8571", "L8572"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8577_one_drop_matched_top_gaps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8577_one_drop_matched_top_gaps/_proof|_proof]]: Low-branch matched-top close gaps are rare jointly with absence of original strict members.

***

On the one-drop law, consider two genuine three-height original canonical forms with a common unique highest actual label of height J, whose actual signed normalized coefficients at that label cancel. Restrict both actual branches V_i=v2(DT_i)+log2(3)*v3(DT_i) to V_i<=J/16. The probability of the intersection of no strict original member and existence of a distinct norm gap below two in this class tends to zero as the deterministic minimum-height bound tends to infinity. Unequal normalizers and lower widths, the Q=1 divisor family and formal zero lower pencils are included. The zero-pencil projection is counted once per lower recipe, uniformly over all top completions. High branches and nonshared-top cancellations are outside the statement.

[[theory/g0_cycles/L8577_one_drop_matched_top_gaps/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]]; [[theory/g0_cycles/L8570_normalized_primitive_gluing/_index|L8570 supplies primitive gluing with actual normalizers]]; [[theory/g0_cycles/L8571_repunit_quotient_classification/_index|L8571 supplies the complete repunit quotient classification]]; [[theory/g0_cycles/L8572_one_drop_local_prime_tails/_index|L8572 supplies single-prime local tails and local small-norm projection]].
