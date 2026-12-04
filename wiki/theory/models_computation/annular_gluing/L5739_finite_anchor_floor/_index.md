---
name: theory/models_computation/annular_gluing/L5739_finite_anchor_floor
title: "A finite floor for critical anchors"
desc: "A complete exact census of eligible anchors below 2^29 uses literal gain trees, finite source caps and thirteen complete source partitions."
tags: []
sources: []
id: L5739
statement: "For a literal positive integer P16 failure, its first maximizing support on [1,T], as defined in L5724, is at least 2^29=536870912. This conditional anchor floor uses the finite core, exact reverse gain constraints and the full retained census; it is not a source cutoff or a uniform exclusion of all anchors."
status: proved
tier: 0
depends_on: [L5724, L5729, L5730, L5736]
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# A finite floor for critical anchors

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5739_finite_anchor_floor/_proof|_proof]]: A complete exact census of eligible anchors below 2^29 uses literal gain trees, finite source caps and thirteen complete source partitions.

[[theory/models_computation/annular_gluing/L5739_finite_anchor_floor/evidence/_index|evidence/]]: Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim.

***

The [argument](_proof.md) establishes the displayed statement at author
standing. No independent review or proof of integer P16 is claimed.

**Dependency roles.** [[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|L5724 supplies the critical anchor, source cap and depth inequalities]];
[[theory/models_computation/annular_gluing/L5729_joint_critical_bounds/_index|L5729 supplies the common gain floor after reverse valuation eleven]];
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|L5730 supplies the complete fixed-anchor source partition]];
[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_index|L5736 makes the census envelope construction independent of convergence]].

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|source-height closure analysis]] explains the
uniform exclusion gap and the scope of the failed repairs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5739_finite_anchor_floor/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact coverage.

## Roadmap

The stated result is author-recorded, tier 0. Uniform exclusion of all
coherent original-source cells remains open; it is not inferred from these
finite constructions or examples.
