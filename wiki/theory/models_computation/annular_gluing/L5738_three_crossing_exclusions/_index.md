---
name: theory/models_computation/annular_gluing/L5738_three_crossing_exclusions
title: "Three complete first-crossing source exclusions"
desc: "Exact signed-shell source partitions exclude three specified integer anchors from the first-crossing class of a P16 failure."
tags: []
sources: []
id: L5738
statement: "No positive odd integer P16 failure has first-crossing anchor, as defined in L5737, equal to 32428961494589, 28825743550745 or 102328708446629. The source intervals use gain cap 12, the actual finite anchor profiles, exact original binary occupancy and all required singleton rank tests. This is a conditional finite anchor exclusion, not an unconditional source cutoff."
status: proved
tier: 0
depends_on: [L5737, L5736, L5730]
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Three complete first-crossing source exclusions

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/_proof|_proof]]: Exact signed-shell source partitions exclude three specified integer anchors from the first-crossing class of a P16 failure.

[[theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/evidence/_index|evidence/]]: Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim.

***

The [argument](_proof.md) establishes the displayed statement at author
standing. No independent review or proof of integer P16 is claimed.

**Dependency roles.** [[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/_index|L5737 supplies the anchor class, gain cap and finite source bounds]];
[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_index|L5736 supplies finite construction of every queried profile]];
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|L5730 supplies the sound original-source partition and rank guard]].

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|source-height closure analysis]] explains the
uniform exclusion gap and the scope of the failed repairs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact coverage.

## Roadmap

The stated result is author-recorded, tier 0. Uniform exclusion of all
coherent original-source cells remains open; it is not inferred from these
finite constructions or examples.
