---
name: theory/g2_divergence/L4731_bounded_non_one_entry_height
title: Bounded non-one inverse complexity cannot pay late entries
desc: A uniform height bound for prefixes with boundedly many exponents at least two forces sublinear normalized gain at late GE heads.
tags: []
sources: []
id: L4731
statement: >-
  Let a positive odd ternary inverse path from y to z have r
  exponents at least two and any number of exponents one. Put
  theta=log(2)/log(3) and delta=theta^(r+1). Then
  (z+1)/2>=((y+1)/2)^delta. If y=2^s*x+d is a GE entry from L4730
  and the path has multiplier G, then
  G/2^s <= (x+287/115)/(2*((x+1)/2)^delta-1).
  Along late heads of one fixed divergent ordinary original with
  its entire entry price P_entry, no fixed bound on r can supply
  G>2^s*P_entry cofinally. Any such paying prefixes have r growing
  at least on the order of log log x. This counts the entire
  competing prefix, not excess complexity over the original.
status: proved
tier: 0
depends_on: [L4706, L4730]
created: 2026-10-28T22:37:28Z
updated: 2026-12-09T08:08:24Z
---

# Bounded non-one inverse complexity cannot pay late entries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4731_bounded_non_one_entry_height/_proof|_proof]]: Integral all-one runs give a power-law height lower bound; other ternary inverse exponents cannot shrink height.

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

The stated sublinear normalized-gain bound at late GE heads is closed at author standing (tier 0; no independent review or Lean formalization). Closing the paid-entry supplier gap in [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|the paid-entries sketch]] remains open.
