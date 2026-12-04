---
name: theory/g0_cycles/L8582_one_drop_properness
desc: "Positive proper-rational probability for both one-drop laws."
tags: []
sources: []
id: "L8582"
statement: "For the UOD law of L8569 with M>=1 and E>=3, the probability that the literal cycle has reduced denominator greater than one is at least 1/4. For the mixed law of L8581 it is at least (1-2^(-M))/4. In either law an event whose probability tends to one intersects the proper cycles with probability at least 1/4-o(1); no independence is required."
status: "proved"
tier: 0
depends_on: ["L8569", "L8581"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8582_one_drop_properness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8582_one_drop_properness/_proof|_proof]]: Positive proper-rational probability for both one-drop laws.

***

For the UOD law of L8569 with M>=1 and E>=3, the probability that the literal cycle has reduced denominator greater than one is at least 1/4. For the mixed law of L8581 it is at least (1-2^(-M))/4. In either law an event whose probability tends to one intersects the proper cycles with probability at least 1/4-o(1); no independence is required.

[[theory/g0_cycles/L8582_one_drop_properness/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the UOD block law]]; [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the mixed block law]].
