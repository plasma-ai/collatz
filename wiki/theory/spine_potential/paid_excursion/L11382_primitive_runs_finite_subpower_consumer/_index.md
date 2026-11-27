---
name: theory/spine_potential/paid_excursion/L11382_primitive_runs_finite_subpower_consumer
title: "L11382: Primitive run bounds imply finite subpower stopping"
desc: "A logarithmic primitive run bound yields subpower finite stopping and bounded finite-part ordinary moments without a uniform source price."
tags: []
sources: []
id: L11382
statement: |
  Assume L5196's fixed-run budget and suppose there are uniform
  a,b>=0 such that every positive admitted primitive shortcut-three
  word V ending at z has R(V)<=a log(z+1)+b.
  Then for every epsilon>0 there are uniform finite A_epsilon,
  B_epsilon such that L(V)<=A_epsilon(z+1)^epsilon for every such V
  and sigma(n)<=B_epsilon(n+1)^epsilon whenever sigma(n) is finite.
  For every p>0 the finite-part ordinary means
  X^(-1) sum_(1<=n<X, sigma(n)<infinity) sigma(n)^p
  are uniformly bounded over integers X>=2.
  Constants need not be effective. No infinite sigma is excluded,
  and a polylogarithmic conclusion is not asserted.
status: proved
tier: 0
depends_on: [L11381, L11379, L9030]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11382: Primitive run bounds imply finite subpower stopping

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11382_primitive_runs_finite_subpower_consumer/_proof|_proof]]: A logarithmic primitive run bound yields subpower finite stopping and bounded finite-part ordinary moments without a uniform source price.

***

This is an author-recorded conditional or elementary result, tier 0. No independent verification or proof of L529 is claimed.

Read [the complete argument](_proof.md).

**Dependency roles.** [[theory/spine_potential/paid_excursion/L11381_uniform_run_height_consumer/_index|L11381 supplies the source-uniform peak estimate]]; [[theory/spine_potential/paid_excursion/L11379_primitive_finite_stopping_equivalences/_index|L11379 converts primitive subpower length to finite stopping]]; [[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|L9030's proof supplies the unconditional finite-precision ordinary tail]]. Its separate source-price hypothesis is not assumed.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|exact evidence]] tests the
native identities, required finite originals, boundary cases and controls.
From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Finite tests do not verify an ineffective estimate or an infinite quantifier.

## Roadmap

The stated implication has no open proof obligation at author standing; its premises retain their qualifications. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native-interface sketch]] identifies
what this result supplies and the remaining original-source bound.
