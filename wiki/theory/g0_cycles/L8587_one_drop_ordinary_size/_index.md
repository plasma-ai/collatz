---
name: theory/g0_cycles/L8587_one_drop_ordinary_size
desc: "Uniform ordinary size or a finite local constant exception for original forms."
tags: []
sources: []
id: "L8587"
statement: "There are absolute constants c>0 and H0 such that on every UOD or mixed one-drop source with minimum height at least H0, every nonzero original canonical triangle, ordinary pair or original bounded member, after its actual primitive division, either belongs to a fixed finite family of local formal-constant templates or has absolute value at least c*2^J, where J is its largest active height. Every nonzero constant exception is an integer and has norm at least one. Inactive presentation anchors are included. This gives no prime-valuation bound for the bounded family."
status: "proved"
tier: 0
depends_on: ["L8569", "L8581"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8587_one_drop_ordinary_size

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8587_one_drop_ordinary_size/_proof|_proof]]: Uniform ordinary size or a finite local constant exception for original forms.

***

There are absolute constants c>0 and H0 such that on every UOD or mixed one-drop source with minimum height at least H0, every nonzero original canonical triangle, ordinary pair or original bounded member, after its actual primitive division, either belongs to a fixed finite family of local formal-constant templates or has absolute value at least c*2^J, where J is its largest active height. Every nonzero constant exception is an integer and has norm at least one. Inactive presentation anchors are included. This gives no prime-valuation bound for the bounded family.

[[theory/g0_cycles/L8587_one_drop_ordinary_size/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies UOD height occupation and literal denominators]]; [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the same deterministic geometry for the mixed law]].
