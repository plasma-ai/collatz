---
name: theory/models_computation/L9642_variable_prefix_zero_fibre
desc: "A four-block transfer grammar retains its mixed exact-zero fibre and constructs literal residuals after classifying that fibre."
tags: []
sources: []
id: L9642
statement: |
  Let P_0=(1,2), P_1=(2,1), V_0=(1,1,2,1,1,3,3),
  V_1=(4,1,2,1,1,1,2). Every cyclic concatenation of the four
  blocks P_i V_j, including pure repetitions, has a literal even-sum
  residual with original numerator 0<abs(N)<2D, support at most four,
  mass at most ten and height at most six. In coordinates c=y-x at
  the two-step prefix endpoint, the exact cyclic zero values are
  12508/13085,25074/13085,16326/13085,28892/13085 and 4140/2617.
  The last is realized by the mixed block cycle (P_0 V_0)(P_1 V_1);
  none of the five values is an even integer.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9642_variable_prefix_zero_fibre

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9642_variable_prefix_zero_fibre/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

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
