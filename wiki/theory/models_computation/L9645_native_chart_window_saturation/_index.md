---
name: theory/models_computation/L9645_native_chart_window_saturation
desc: "Native even-pair congruences repair relative windows, but unlimited lookahead at fixed weights still saturates nonintegrality."
tags: []
sources: []
id: L9645
statement: |
  For the three native charts at a proper UU square as in L9644,
  take any positive rational complete source with D>0 and any positive
  odd weights making every induced map c_(s+1)=ell_s c_s+beta_s contract
  after weighting. Clear denominators to N c_(s+1)=M c_s+L, and set
  g=gcd(N,M). If 2g divides L, choose coprime N',M' and t_0,t_1
  with N't_1-M't_0=(L/g)/2. Every ordinary weighted difference belongs
  to 2(h't_1-h t_0) modulo 2(N'h-M'h'). Joining this with the actual
  native relative cylinder gives a sound strict energy-window consumer:
  a common strict window and a nonzero homogeneous edge exclude an
  ordinary source. At fixed cuts and weights, if the source is nonintegral,
  then for every fixed real center sufficiently long joint lookahead
  makes all three strict windows contain that center. Conversely an
  ordinary source with a nonzero homogeneous edge has no such certificate.
  Thus unlimited joint lookahead does not itself establish nonintegrality.
status: proved
tier: 0
depends_on: [L9644]
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9645_native_chart_window_saturation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9645_native_chart_window_saturation/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

**Dependency roles.** [[theory/models_computation/L9644_short_square_native_nonvanishing/_index|L9644 supplies the three native charts, unit-conductor endpoints and homogeneous nonzero edge]].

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
