---
name: theory/models_computation/L9638_joint_source_energy_congruences
desc: "Source-derived relative and absolute congruences sharpen the energy consumer and saturate nonintegrality at fixed weights."
tags: []
sources: []
id: L9638
statement: |
  For a positive cyclic 3x+1 source with original D>0, a nonempty
  contiguous block parsing and positive odd weights h_s, let T_s=2^a_s,
  Q_s=3^k_s, B_s be its affine numerator and H_s=T_s h_s-Q_s h_(s+1)>0.
  Put p_s=B_s h_s h_(s+1)/H_s and alpha_s=(T_s h_s+Q_s h_(s+1))/H_s.
  The weighted differences satisfy the cyclic quadratic energy identity.
  Their ordinary integer classes may be taken either from the actual
  lookahead cylinders, or from their join with
  d_s congruent to h_(s+1) B_s T_s^(-1) modulo H_s.
  If all strict windows (p_s-alpha_s n_s^+/2,p_s-alpha_s n_s^-/2)
  intersect, where n_s^+ and n_s^- are the nearest nonzero members of
  those classes, and some class is nonzero or the p_s are not all equal,
  the source is nonintegral. For the joint classes and fixed contracting
  weights, such a certificate exists at finite lookahead if and only if
  the source is nonintegral. In the nonintegral case center zero suffices
  when 2^(a(U_s W_s)+1)>rho_s+D ceil(h_(s+1) B_s/H_s) at every cut.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9638_joint_source_energy_congruences

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9638_joint_source_energy_congruences/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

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
