---
name: theory/g2_divergence/L4733_mixed_paid_entry_family
title: A mixed inverse family pays a complete entry with gain 729/512
desc: Explicit ordinary words improve the whole finite entry maximum, but their congruence guard cannot recur after an existing normalized GE block.
tags: []
sources: []
id: L4733
statement: >-
  For every integer z>=0, let n=5971968*z+7335,
  y=4194304*z+5151, x=10077696*z+12379, and X=19131876*z+23503.
  The actual shortcut word from n to X is 11101101110, reaching
  x after four steps with price 27/16. The actual word from y to X
  is 11111010111100101110. Their full price ratio is 729/512>1.
  At z=0, the maximum ordinary ancestor multipliers are
  M(12379)=27/16 and M(23503)=4782969/1048576, attained at 7335
  and 5151 respectively. Thus a GE block can strictly increase
  the normalized complete ancestor maximum. The family head
  parameter m=(x-31)/36 is 343 modulo 279936 and has no preceding
  normalized GE block. This family alone does not cover arbitrary
  entries or supply recurring gain along an established GE tail.
status: proved
tier: 0
depends_on: [L4730]
created: 2026-10-28T22:37:28Z
updated: 2026-12-09T08:08:24Z
---

# A mixed inverse family pays a complete entry with gain 729/512

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4733_mixed_paid_entry_family/_proof|_proof]]: Literal affine word equations supply the all-parameter merger; complete finite forward resolution certifies the two small ancestor maxima.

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

The stated mixed paid-entry improvement and non-recurrence obstruction are closed at author standing (tier 0; no independent review or Lean formalization). Closing the paid-entry supplier gap in [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/_index|the paid-entries sketch]] remains open.
