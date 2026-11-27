---
name: theory/spine_potential/paid_excursion/L11379_primitive_finite_stopping_equivalences
title: "L11379: Primitive length and finite stopping growth classes"
desc: "Polylogarithmic and subpower primitive length bounds are equivalent to their finite coefficient-stopping counterparts."
tags: []
sources: []
id: L11379
statement: |
  Use positive shortcut three and the primitive words of L11378.
  Let PL(K) mean that some A>0 bounds every primitive length by
  A(1+log(z+1))^K, where z is its endpoint. Let SL(K) mean that
  some B>0 bounds sigma(n) by B(1+log(n+1))^K for every positive n
  with finite sigma(n). For K>=0, PL(K) implies SL(143K/10)
  and SL(K) implies PL(143K/10).
  Moreover, the assertion that for every epsilon>0 a uniform
  A_epsilon bounds all primitive lengths by A_epsilon(z+1)^epsilon
  is equivalent to the assertion that for every epsilon>0 a uniform
  B_epsilon bounds all finite sigma(n) by B_epsilon(n+1)^epsilon.
  Neither assertion assumes or concludes that all sigma(n) are finite.
  These implications use Rhin's published two-logarithm lower bound.
status: proved
tier: 0
depends_on: [L11378, L9017]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11379: Primitive length and finite stopping growth classes

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11379_primitive_finite_stopping_equivalences/_proof|_proof]]: Polylogarithmic and subpower primitive length bounds are equivalent to their finite coefficient-stopping counterparts.

***

This is an author-recorded conditional or elementary result, tier 0. No independent verification or proof of L529 is claimed.

Read [the complete argument](_proof.md).

**Dependency roles.** [[theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition/_index|L11378 supplies finite excursion starts and contraction budgets]]; [[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017 supplies the canonical live factorization]].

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
