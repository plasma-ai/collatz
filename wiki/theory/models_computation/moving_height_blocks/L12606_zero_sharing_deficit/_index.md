---
name: theory/models_computation/moving_height_blocks/L12606_zero_sharing_deficit
desc: |
  L12606: Pointwise zero deficit for native supplier sharing fails at heights 75 and 90 when all competing positive sources are retained.
tags: []
sources: []
id: L12606
statement: |
  For every h>=71, every proper reveal depth r and every source
  u in the unchanged A_h with positive p-moment increment D_u,
  use the all-exchange graph of L12603 and the full positive load
  L_v=sum_(z positive,z~v)D_z of every negative neighbor v.
  Then rho_u=sum_(v negative,v~u)S_v/L_v>=1.
  Equivalently the specified supplier-sharing allocation has zero
  residual at every positive source. No assertion about the optimum
  over all other allocations is included.
status: refuted
tier: 0
depends_on: [L12603]
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T11:29:23Z
---

# theory/models_computation/moving_height_blocks/L12606_zero_sharing_deficit

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12606_zero_sharing_deficit/_refutation|_refutation]]: L12606: Exact author refutation with original-source scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is asserted.

**Refutation.** [The scoped argument](_refutation.md) retains the original sources,
heights, carries and native membership.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|shared evidence contract]]
states the finite scope, arithmetic, dependencies and runtime. It
regenerates all checked populations and keeps checks active under
Python optimization. The unbounded statements rely on the written
arguments, not on finite extrapolation.

## Roadmap

The pointwise assertion is refuted at the intended high-height
scope. The tested repair keeps the positive-part cost
sum_r sum_u D_u(1-rho_u)_+ and seeks its stated global allowance.
The displayed selected-source costs are tiny compared with that
allowance, but pay no other sources or depths. Its uniform bound
and every later-block obligation remain open.
