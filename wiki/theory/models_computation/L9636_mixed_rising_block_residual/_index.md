---
name: theory/models_computation/L9636_mixed_rising_block_residual
desc: "Every mixed cyclic interleaving of two specified rising 17-step blocks has a literal nonzero boundary difference below two."
tags: []
sources: []
id: L9636
statement: |
  Let U=(4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3) and
  V=(1,2,2,2,3,2,1,1,1,1,2,2,1,2,1,1,2). For every finite cyclic
  concatenation of n>=2 copies of U and V containing both types, use its
  one complete positive rational 3x+1 source and original conductor
  D_n=2^(27n)-3^(17n). Some adjacent block-boundary rotations x_a,x_b
  satisfy 0<abs(x_b-x_a)<2. The literal vector e_b-e_a has even sum,
  support two, mass two, height one, and original numerator in the strict
  band 0<abs(rho_b-rho_a)<2D_n. In particular no such complete source is
  an ordinary positive odd integer cycle. Each component's least ordinary
  realizer rises: U takes 165 to 167 and V takes 171 to 175.
status: proved
tier: 0
depends_on: ["L9633"]
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9636_mixed_rising_block_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9636_mixed_rising_block_residual/_proof|_proof]]: Exact derivation and scope of the claim.

***

The [proof](_proof.md) applies [[theory/models_computation/L9633_complete_source_energy_residual/_index|the complete-source energy criterion]] with all weights one. The hypotheses hold uniformly in the order and number of blocks, although neither component is a good least-realizer descent. This advances that particular parsing obstruction; it does not cover arbitrary cycle words or assert that every finer parsing of these words fails.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean proof is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/_index|shared exact evidence]] checks the stated finite witnesses and controls; the infinite conclusion rests on the written proof. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py
```

## Roadmap

The stated result is proved at author-recorded standing. [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|The residual sketch]] keeps the universal ordinary-source selection problem open. This claim does not prove cycle exclusion.
