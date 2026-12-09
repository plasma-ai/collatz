---
name: theory/g2_divergence/L4730_ge_inverse_entry_factorization
title: A GE inverse competitor factors through its entire entry price
desc: Equal-odd-count inverse words cannot save halving cost on a GE suffix; all profitable ancestors factor through a bounded-offset dyadic entry.
tags: []
sources: []
id: L4730
statement: >-
  For the positive shortcut map T, let an odd head x=36m+31, m>=0 integer, follow
  J>=1 literal blocks from {1110110,1101110} to X, with k=5J odd
  steps, beta=243/128 and H=287/115. Every positive odd ancestor y
  reaching X in exactly k odd steps has y=2^s*x+d, where s is a
  nonnegative integer, d is a nonnegative integer, d/2^s<H, and its
  multiplier is beta^J/2^s. More generally no inverse competitor
  with the same odd count as an odd suffix of this GE path ending at X has
  smaller total halving exponent. Let S_J be all realized pairs
  (s,d), and let M(z) be the maximum multiplier of any ordinary
  positive ancestor of z, allowing the empty path. Then M is finite
  and attained, and M(X)/beta^J=max_{(s,d) in S_J} 2^(-s)*M(2^s*x+d).
  An ancestor with at least k odd steps and earlier prefix gain G
  beats an unchanged original entry of price P_entry precisely when
  G>2^s*P_entry. At a positive-potential minimum in a merger-closed
  class, an ancestor with fewer than k odd steps cannot beat the
  entire original price.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:37:28Z
updated: 2026-12-09T08:08:24Z
---

# A GE inverse competitor factors through its entire entry price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_proof|_proof]]: The small ternary suffix-offset window prevents a first negative scale and yields the exact inverse-maximum formula.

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

The stated GE inverse-entry factorization is closed at author standing (tier 0; no independent review or Lean formalization). Closing the paid-entry supplier gap in [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|the paid-entries sketch]] remains open.
