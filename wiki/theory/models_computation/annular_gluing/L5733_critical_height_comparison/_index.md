---
name: theory/models_computation/annular_gluing/L5733_critical_height_comparison
title: "A separated critical-height supplier"
desc: "A deep integer source with a failed first comparison has a first supporting integer larger than itself."
tags: []
sources: []
id: L5733
statement: "For every positive odd integer m>1 whose first c=16 rank comparison fails, the first maximizing support z on [1,j_1] satisfies z<m and lambda(z)<=lambda(m)."
status: refuted
tier: 0
depends_on: [L5007, L5721]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# A separated critical-height supplier

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5733_critical_height_comparison/_refutation|_refutation]]: A deep integer source with a failed first comparison has a first supporting integer larger than itself.

[[theory/models_computation/annular_gluing/L5733_critical_height_comparison/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

The universal sufficient comparison fails even at a deep source. Its failure does not refute P16: the displayed source drops rank at an allowed later time.

**Dependency role.** [[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007 supplies the finite rank definition]].
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721 supplies the sharp prefix envelope used to verify the deep-source qualification]].

**Standing.** Author-recorded refutation, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5733_critical_height_comparison/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
