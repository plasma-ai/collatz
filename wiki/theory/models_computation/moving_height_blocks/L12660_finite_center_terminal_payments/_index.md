---
name: theory/models_computation/moving_height_blocks/L12660_finite_center_terminal_payments
desc: |
  L12660: Exact complete-core reveal and terminal center payments fit both allowances on the stated finite heights.
tags: []
sources: []
id: L12660
statement: |
  For the unchanged native fields, full-slice K, allowances and positive
  residuals defined in L12657, the following strict upper bounds hold:
  at h12, CENTER_(p,2)/L_p<0.280467550 and CENTER_(Y,2)/L_Y<0.040175975;
  at h14, the corresponding bounds are0.210162621 and0.029393712.
  At h12, TC_(p,2)/L_p<0.089238285 and TC_(Y,2)/L_Y<0.012730621;
  at h16, the corresponding bounds are0.026519569 and0.003580461.
  The signed Cauchy norm expression in L12657, divided by the same
  allowances, is below0.097295491 and0.013878935 at h12,
  and below0.038000607 and0.005202868 at h16.
  All native originals, both first-block families, full carries and
  original freezes are included. No unbounded height statement is asserted.
status: proved
tier: 0
depends_on: [L12657]
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T13:30:47Z
---

# theory/models_computation/moving_height_blocks/L12660_finite_center_terminal_payments

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12660_finite_center_terminal_payments/_proof|_proof]]: L12660: Author argument at its exact native and conditional scope.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is asserted.

**Argument.** [The exact scoped argument](_proof.md) states the proof or counterexample and its limitations.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L12657_center_terminal_transport/_index|L12657 defines the native fields and converts their center residuals into feasible payment]].

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared evidence contract]] specifies domains, arithmetic, dependencies and runtime. Finite tests do not certify an open uniform premise.

## Roadmap

Extend the native arithmetic estimate beyond the tested finite heights. These payments do not establish a continuing trend, an all-height certificate, or any pointwise descent result.
