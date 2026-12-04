---
name: theory/models_computation/L9640_ten_type_integer_escape
desc: "A complete bounded integer continuation graph excludes arbitrary interleavings of ten full block-type alphabets."
tags: []
sources: []
id: L9640
statement: |
  Every positive cyclic 3x+1 exponent word admitting a parsing into
  blocks whose (length,weight) belongs to
  {(3,5),(4,7),(5,8),(6,10),(7,12),(8,13),(9,15),(10,16),(12,20),(17,27)}
  is nonintegral. All cut values are at most P=88068513601/5077565.
  An ordinary cycle in this grammar would contain a strict rise of type
  (17,27); the complete reachable continuation graph after the twelve
  possible rising seeds has fifteen vertices, twenty edges and no cycle.
  At most three allowed blocks, including the initial rise, can follow
  such a seed. Fixed ordinary blocks are absent. Every covered rational
  source has a literal even-sum residual with original 0<abs(N)<D,
  support at most three, mass at most 5P+6 and height at most 3P+4.
status: proved
tier: 0
depends_on: [L9638]
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9640_ten_type_integer_escape

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9640_ten_type_integer_escape/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

**Dependency roles.** [[theory/models_computation/L9638_joint_source_energy_congruences/_index|L9638 supplies the absolute integer-edge class and the zero-center exclusion test]].

## Standing and verification

Author-recorded proof, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/_index|shared exact evidence]] recomputes the
specified finite domains, original numerators, costs and native controls.
Finite tests do not replace the written argument for an unbounded conclusion.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/main.py
```

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/_index|source-transfer sketch]] keeps universal interval selection
open and distinguishes restricted family coverage from the cycle-exclusion target.
