---
name: theory/g2_divergence/L4732_bounded_inverse_power_banks
title: Boundedly many inverse powers from a finite word bank are proper
desc: Positive ancestors obtained with boundedly many changing inverse powers from a fixed finite shortcut-word bank tend uniformly to infinity with their targets.
tags: []
sources: []
id: L4732
statement: >-
  Fix a finite bank of nonempty ternary shortcut words and an
  integer R>=0. Among positive ordinary ancestors Y of a target X
  obtained by at most R successive inverse powers of words in the
  bank, the minimum Y tends to infinity as X tends to infinity,
  uniformly in the chosen words and their nonnegative powers.
  For an expanding word (P*z+C)/H, P=3^O>H=2^L, C>0,
  Delta=P-H, and an integral positive h-fold inverse Y, one has
  P^h*(Delta*Y+C)=H^h*(Delta*X+C) and
  Y>=((Delta*X+C)^(log(H)/log(P))-C)/Delta.
  Such bounded-bank prefixes, even followed by arbitrary GE
  suffixes as in L4730, cannot fully pay cofinally late entries of
  one fixed divergent ordinary original. Unbounded changes and
  growing banks are outside the statement.
status: proved
tier: 0
depends_on: [L4706, L4730]
created: 2026-10-28T22:37:28Z
updated: 2026-12-09T08:08:24Z
---

# Boundedly many inverse powers from a finite word bank are proper

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4732_bounded_inverse_power_banks/_proof|_proof]]: Exact inverse-power divisibility and positive height bounds remain proper under a bounded number of word changes.

***

**Standing.** Complete author-recorded argument, tier 0. No independent
verification or solution of GE_bin or L528 is asserted.

The shortcut map is T(n)=(3n+1)/2 for odd n and n/2 for even n.
An odd step with exponent a means the actual map (3n+1)/2^a to an odd
integer. A word's price is its multiplier 3^k/2^A, including every
step of the stated path. The empty word has price one.

The [_proof.md](_proof.md) gives the argument, hypotheses and controls.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|paid-entry sketch]] locates the remaining
supplier gap. The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/evidence/_index|exact evidence]] checks
the stated finite domains and witnesses; it does not establish an
infinite source or an unproved coverage statement.

## Roadmap

The stated uniform divergence of bounded-power inverse banks is closed at author standing (tier 0; no independent review or Lean formalization). Closing the paid-entry supplier gap in [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|the paid-entries sketch]] remains open.
