---
name: theory/g0_cycles/L8585_mixed_canonical_carriers
desc: "Simultaneous canonical carriers and transported local prime tails."
tags: []
sources: []
id: "L8585"
statement: "On the mixed law of L8581, for every fixed a>0, with probability 1-o(1) all nonzero original canonical triangles and primitive ordinary pairs of maximum height J satisfy v3(DT)<=aJ; all such nonaligned forms also satisfy v2(DT)<=aJ. There is an absolute C_B>4 such that a form with v2(DT)>aJ has nonclosing support span less than aJ/C_B on the same type of high-probability event, including aligned forms. The fixed-recipe local single-prime bounds and bounded local small-norm consequence of L8572 also hold with r<=k0 and smaller absolute exponential rates, retaining its nonalignment and formal-constant exceptions."
status: "proved"
tier: 0
depends_on: ["L8581", "L8584", "L8572", "L8573", "L8579"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8585_mixed_canonical_carriers

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8585_mixed_canonical_carriers/_proof|_proof]]: Simultaneous canonical carriers and transported local prime tails.

***

On the mixed law of L8581, for every fixed a>0, with probability 1-o(1) all nonzero original canonical triangles and primitive ordinary pairs of maximum height J satisfy v3(DT)<=aJ; all such nonaligned forms also satisfy v2(DT)<=aJ. There is an absolute C_B>4 such that a form with v2(DT)>aJ has nonclosing support span less than aJ/C_B on the same type of high-probability event, including aligned forms. The fixed-recipe local single-prime bounds and bounded local small-norm consequence of L8572 also hold with r<=k0 and smaller absolute exponential rates, retaining its nonalignment and formal-constant exceptions.

[[theory/g0_cycles/L8585_mixed_canonical_carriers/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the source and reset geometry]]; [[theory/g0_cycles/L8584_mixed_wrap_content/_index|L8584 supplies the simultaneous short-wrap content payment]]; [[theory/g0_cycles/L8572_one_drop_local_prime_tails/_index|L8572 supplies the exact local cylinder arguments]]; [[theory/g0_cycles/L8573_one_drop_binary_reset/_index|L8573 supplies the binary unit-selection argument]]; [[theory/g0_cycles/L8579_one_drop_ternary_localization/_index|L8579 supplies the ternary residual localization]].
