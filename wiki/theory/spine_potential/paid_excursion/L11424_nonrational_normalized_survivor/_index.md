---
name: theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor
title: "L11424: Nonrational normalized survivor series"
desc: "A positive coefficient survivor has nonrational normalized state and carry generating series."
tags: []
sources: []
id: L11424
statement: |
  For the positive-integer shortcut map T, with o_u the number of odd
  values among T^0(m),...,T^(u-1)(m), let sigma(m) be the first u>=1
  with 3^o_u/2^u<1, and sigma(m)=infinity when no such u exists.
  Put X_n=T^(4n)(m), O_n=o_(4n),
  16X_(n+1)=3^(O_(n+1)-O_n)X_n+b_n,
  Y_n=X_n/3^O_n and g_n=b_n/3^O_(n+1).
  If m is one fixed positive integer and sigma(m)=infinity, then
  sum Y_n z^n and sum g_n z^n are nonrational over Q(z).
status: proved
tier: 0
lean: Collatz.L11424.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-11T20:50:35Z
---

# L11424: Nonrational normalized survivor series

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_proof|_proof]]: A positive coefficient survivor has nonrational normalized state and carry generating series.

***

The proof uses finite projective recurrence states, the actual carry dictionary and positive ordinary integrality. It does not replace the trajectory by a free binary or 2-adic word. Negative cycles have rational normalized series.

**Standing.** The [complete author proof](_proof.md) has no independent verification. The declaration named in the `lean:` field, `Collatz.L11424.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its proof pigeonholes on windows of parity words and compares 3-adic units in place of the ℓ-adic valuation step. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

## Verification

The [[research/spine_potential/paid_excursion/weighted_kernels/evidence/_index|retained exact witnesses]] test the finite identities and controls. They do not prove an open asymptotic bound or confer an independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/weighted_kernels/_index|full argument and exact remaining height gap]] retain the fixed original and every endpoint.
