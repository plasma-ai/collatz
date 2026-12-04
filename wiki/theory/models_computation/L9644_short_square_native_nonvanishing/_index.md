---
name: theory/models_computation/L9644_short_square_native_nonvanishing
desc: "A proper short square and positive native differences eliminate the all-zero weighted vector on any hypothetical nonterminal ordinary source."
tags: []
sources: []
id: L9644
statement: |
  Every hypothetical primitive nonterminal positive integer 3x+1
  cycle has exponent mean A/K<7/4 and a proper consecutive square UU,
  where U is (1),(2),(1,2) or (2,1). At a native prefix P use the
  coordinate c_P(x)=epsilon_P(f_P(x)-x), with epsilon_P the sign
  making its slope positive. Choose cuts at the two occurrences of U
  and one further cut; use chart U at the first two cuts and the native
  one-step chart at the third. All chart values are positive even
  integers, their affine slope product is 3^K/2^A<1, and the first
  edge has zero offset. Positive odd contracting weights exist with
  the explicit construction in the proof. For every such weight choice
  the first weighted native difference is strictly negative, so the
  weighted difference vector is not identically zero. Each difference
  has coefficient sum zero, support at most four, mass at most
  2(h_s+h_(s+1)) and height at most 2 max(h_s,h_(s+1)).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9644_short_square_native_nonvanishing

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9644_short_square_native_nonvanishing/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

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
