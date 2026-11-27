---
name: theory/g2_divergence/L9437_cofinal_pd_bank_schemas
title: "Cofinal original-pd bank schemas"
desc: "A minimal limiting phase-and-mask system supplies cofinal finite interpolation schemas at fixed refinement, with uncontrolled span and complete source price."
tags: []
sources: []
id: L9437
statement: |
  Under DIV/H2 for one positive shortcut Collatz integer orbit,
  there is a fixed refinement h such that for each fixed interpolation
  order m a finite bank schema realizing the L4394 interpolation
  columns occurs at cofinally many onsets on the full original pd mask.
  The schema has fixed relative offsets, quotient rows and modified
  clock increments. Its finite span may depend on m and the orbit;
  no rate or onset bound is asserted. For a fixed selector with last
  offset D, the full source at onset b is A_b=3^(h+k_b)A_rel and
  its constant is 2^(b+D)N_0-z_0 A_b. Recurrence does not remove the
  original-source factor.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4385", "L4394"]
created: 2026-10-28T03:48:09Z
updated: 2026-10-31T20:26:15Z
---

# Cofinal original-pd bank schemas

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9437_cofinal_pd_bank_schemas/_proof|_proof]]: A minimal limiting phase-and-mask system supplies cofinal finite interpolation schemas at fixed refinement, with uncontrolled span and complete source price.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination,
keystone classification or proof of L528 is claimed.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4385 and L4394, which are stale for the same reason; only an
independent re-verification of the whole card lifts the mark.

Under DIV/H2 for one positive shortcut Collatz integer orbit,
there is a fixed refinement h such that for each fixed interpolation
order m a finite bank schema realizing the L4394 interpolation
columns occurs at cofinally many onsets on the full original pd mask.
The schema has fixed relative offsets, quotient rows and modified
clock increments. Its finite span may depend on m and the orbit;
no rate or onset bound is asserted. For a fixed selector with last
offset D, the full source at onset b is A_b=3^(h+k_b)A_rel and
its constant is 2^(b+D)N_0-z_0 A_b. Recurrence does not remove the
original-source factor.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 gives limiting phase data]], which its refutation as stated leaves standing; [[theory/g2_divergence/L4385_bounded_gap_pd_preconditioning/_index|L4385 gives the pd dichotomy]]; [[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394 supplies interpolation on an interior phase interval]].

The [proof](_proof.md) gives the complete argument at this scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/_index|finite evidence owner]] states
its exact inputs, command and limits. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py`.
Finite checks do not replace the written all-order deductions.

## Roadmap

The qualitative statement is complete at author standing. [[theory/g2_divergence/L9434_quantitative_pd_refinement_banks/_index|L9434 gives a separate computable-span construction]]; neither settles the source-height selection.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4385 and L4394 are re-verified.
