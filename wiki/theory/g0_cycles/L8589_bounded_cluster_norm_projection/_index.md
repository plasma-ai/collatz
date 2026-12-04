---
name: theory/g0_cycles/L8589_bounded_cluster_norm_projection
desc: "A vanished same-fixed-point cluster projects strictness to one local event."
tags: []
sources: []
id: "L8589"
statement: "Suppose two nonempty local maps of a literal 3x+1 orbit, from x_a to x_b and from x_c to x_d, have the same rational fixed point phi. An integer-coefficient form T on these labels whose coefficients sum to zero equals A(x_a-phi)+B(x_c-phi), with dyadic rational collapsed coefficients A,B. If exactly one coefficient is zero, nonzero T with N(T)<1 implies N(x-phi)<1 at the surviving label. On the mixed law, for a fixed finite family of such local maps, these projected nonconstant small-norm events have a summable exponential bound in the surviving height, with aligned and formal-constant exceptions handled as in L8585."
status: "proved"
tier: 0
depends_on: ["L8581", "L8585"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8589_bounded_cluster_norm_projection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8589_bounded_cluster_norm_projection/_proof|_proof]]: A vanished same-fixed-point cluster projects strictness to one local event.

***

Suppose two nonempty local maps of a literal 3x+1 orbit, from x_a to x_b and from x_c to x_d, have the same rational fixed point phi. An integer-coefficient form T on these labels whose coefficients sum to zero equals A(x_a-phi)+B(x_c-phi), with dyadic rational collapsed coefficients A,B. If exactly one coefficient is zero, nonzero T with N(T)<1 implies N(x-phi)<1 at the surviving label. On the mixed law, for a fixed finite family of such local maps, these projected nonconstant small-norm events have a summable exponential bound in the surviving height, with aligned and formal-constant exceptions handled as in L8585.

[[theory/g0_cycles/L8589_bounded_cluster_norm_projection/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the positive mixed sources]]; [[theory/g0_cycles/L8585_mixed_canonical_carriers/_index|L8585 supplies the local small-norm payment after denominator clearing]].
