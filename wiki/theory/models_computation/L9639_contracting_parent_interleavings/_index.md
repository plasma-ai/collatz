---
name: theory/models_computation/L9639_contracting_parent_interleavings
desc: "A Wronskian bound excludes every mixed interleaving of a both-contracting Stern--Brocot parent pair."
tags: []
sources: []
id: L9639
statement: |
  Generate ordered parent pairs from ((1),(2)) by
  (U,V) -> (U,UV) or (UV,V). Write T_U=2^a_U, Q_U=3^k_U,
  D_U=T_U-Q_U and B_U for the affine numerator, and similarly for V.
  If D_U>0 and D_V>0, every cyclic concatenation using both U and V
  is nonintegral. Its unit-weight relative energy windows share the
  explicit center (alpha_V p_U+alpha_U p_V)/(alpha_U+alpha_V),
  where p_U=B_U/D_U and alpha_U=(T_U+Q_U)/D_U.
  The full source has a literal even-sum residual with original numerator
  0<abs(N)<D, support at most three, mass at most 5p_U+6 and
  height at most 3p_U+4. The Wronskian identity used is
  B_U D_V-B_V D_U=2^(a_V-1) 3^(k_U-1).
status: proved
tier: 0
depends_on: [L9638]
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9639_contracting_parent_interleavings

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9639_contracting_parent_interleavings/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

**Dependency roles.** [[theory/models_computation/L9638_joint_source_energy_congruences/_index|L9638 supplies the source-cylinder windows and their exact-zero consumer]].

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
