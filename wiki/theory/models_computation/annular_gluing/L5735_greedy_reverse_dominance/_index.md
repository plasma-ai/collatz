---
name: theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance
title: "Greedy dominance in a strict reverse-ballot tree"
desc: "A smallest-cost and smallest-height inverse selector loses a literal strict-ballot continuation at anchor 137."
tags: []
sources: []
id: L5735
statement: "At a fixed positive odd anchor z, among literal inverse paths x_j=(2^a_j x_(j-1)-1)/3 with all x_j>=33 odd and 10 sum(a_i)<19j, retaining at each step only the child of smallest cumulative valuation and smallest height among children not divisible by 3 preserves the existence of every possible further depth."
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Greedy dominance in a strict reverse-ballot tree

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/_refutation|_refutation]]: A smallest-cost and smallest-height inverse selector loses a literal strict-ballot continuation at anchor 137.

[[theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

The proposed compression fails already in a raw literal reverse tree. This does not refute a stronger dominance relation that retains all original-source and rank constraints.

**Standing.** Author-recorded refutation, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
