---
name: theory/models_computation/annular_gluing/L5731_two_anchor_exclusions
title: "Complete source exclusions for two fixed critical anchors"
desc: "Complete exact partitions exclude two specified integer critical anchors at every original source height, without a uniform P16 conclusion."
tags: []
sources: []
id: L5731
statement: "No positive odd integer P16 failure has first shifted-window maximizing support z equal to 32428961494589 or 102328708446629. This is an exclusion conditional on the specified critical anchor, at every original source height; it is not P16 for every integer below a common cutoff."
status: proved
tier: 0
depends_on: [L5014, L5724, L5730, L5728]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Complete source exclusions for two fixed critical anchors

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_proof|_proof]]: Complete exact partitions exclude two specified integer critical anchors at every original source height, without a uniform P16 conclusion.

[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

The two fixed critical-anchor problems close by complete exact source partitions. The finite source cap is a theorem about each anchor, so the certificates cover every possible original height for that anchor.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014 removes the finite core]];
[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|L5724 supplies source and depth caps and first-letter restrictions]];
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|L5730 supplies interval guards]];
[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|L5728 supplies the terminal-one padding used by the exact profile evaluator]].
No unrestricted inverse tree or unconditional source range is claimed to be exhausted.

**Standing.** Author-recorded proof, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
