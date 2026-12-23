---
name: theory/g0_cycles/L10341_two_disagreement_cycle_exclusion
desc: Two differing prefix cuts cannot occur between rotations of a nontrivial positive integer unit cycle.
tags: []
sources: []
id: L10341
statement: Let e=(e_0,...,e_(K-1)) be the exponent word of a primitive cycle of distinct positive odd integers y_i>1 with K>=2 and 2^e_i*y_(i+1)=3*y_i+1, cyclically. For each rotation i put P_i(l)=sum_(h=0)^(l-1)e_(i+h), 0<=l<=K, and let mu be the minimum, over i!=j, of the number of l in {1,...,K-1} for which P_i(l)!=P_j(l). Then mu>=3. The proof consumes L328's published-source effective irrationality measure and a complete integer check of its finite remainder.
status: proved
tier: 0
depends_on:
- L328
created: '2026-10-29T22:30:00Z'
updated: 2026-12-22T21:09:56Z
---

# theory/g0_cycles/L10341_two_disagreement_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10341_two_disagreement_cycle_exclusion/_proof|_proof]]: Two differing prefix cuts cannot occur between rotations of a nontrivial positive integer unit cycle.

***

**Standing.** Author-recorded proof, tier 0. No independent or formal verification is claimed.

**Dependency roles.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the all-denominator irrationality measure]] used to close both exponential tails. Its published-source qualification is retained.

The [_proof](_proof.md) gives the simultaneous reanchoring argument and all seven finite cells. The class includes words with arbitrarily many descent letters; it is not asserted to contain every possible cycle word.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|exact evidence]] reconstructs the complete finite remainder, controls and separate three-disagreement diagnostics.

## Roadmap

[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|L10345
excludes up to four disagreements]] by finding a pair with core below
one. Applying this to all flat records or least ordinary cycles would
require a separate bound on their disagreements.
