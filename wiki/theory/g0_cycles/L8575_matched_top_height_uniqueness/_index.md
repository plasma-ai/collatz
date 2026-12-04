---
name: theory/g0_cycles/L8575_matched_top_height_uniqueness
desc: "Equal actual top coefficients and units do not force equal lower heights."
tags: []
sources: []
id: "L8575"
statement: "For two genuine three-height original canonical forms on a literal one-drop source, orient their common unique highest coefficient positively. If that coefficient and the actual signed normalizing units agree, and the highest label is their only common label, then their lower height pairs agree."
status: "refuted"
tier: 0
depends_on: ["L8569"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8575_matched_top_height_uniqueness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8575_matched_top_height_uniqueness/_refutation|_refutation]]: Equal actual top coefficients and units do not force equal lower heights.

***

For two genuine three-height original canonical forms on a literal one-drop source, orient their common unique highest coefficient positively. If that coefficient and the actual signed normalizing units agree, and the highest label is their only common label, then their lower height pairs agree.

[[theory/g0_cycles/L8575_matched_top_height_uniqueness/_refutation|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]].
