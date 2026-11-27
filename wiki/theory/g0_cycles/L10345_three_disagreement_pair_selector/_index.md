---
name: theory/g0_cycles/L10345_three_disagreement_pair_selector
desc: Open subunit-pair selector on positive primitive words with at most three prefix disagreements.
tags: []
sources: []
id: L10345
statement: For every primitive positive exponent word e of length K>=2, let E=sum e_i, D=2^E-3^K>0 and N_i be its cyclic affine numerators. Suppose all N_i/D>1 and the minimum number of unequal proper prefix sums between distinct rotations is at most three. Then some i!=j satisfies 0<core_6(N_i-N_j)<D, where core_6 removes all factors two and three.
status: open
depends_on: []
created: '2026-10-29T22:30:00Z'
updated: 2026-10-29T23:55:35Z
---

# theory/g0_cycles/L10345_three_disagreement_pair_selector

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open, with no tier. The pair may have more than three differing prefix cuts.

[[theory/g0_cycles/L10344_minimum_support_pair_selector/_index|The minimum-support restriction fails]] on a retained example that the broader choice repairs. [[theory/g0_cycles/L10341_two_disagreement_cycle_exclusion/_index|The two-disagreement exclusion]] does not by itself prove this stronger pair-certificate assertion even on mu<=2; the closed theorem only excludes integer cycles there.

## First tests and scope

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|deterministic first test]] covers 1500 three-descent samples and 113 translated three-copy samples. Each has a subunit pair, with maximum of the minimum normalized core equal to 139/499. This is not complete coverage.

The L1057 obstruction has mu=110, the smaller L2183 obstruction has mu=6,
and its long rank-prefix fixture has mu>=4. These particular obstructions
are outside the proposed domain; no classification of all obstructions
is asserted.

## Roadmap

Control cancellation in the full pair set on the restricted word class,
or find a word in that class with no subunit pair. The shortest-arc
triangle bound used for two sites no longer decays uniformly for three:
three sites may span 2K/3, and 3^(2K/3)/2^K grows because 9>8.

[[theory/g0_cycles/L10346_sparse_pair_selector_classes/_index|The selector holds on two unbounded classes]]. A remaining counterexample must have at least four descent letters and no at-most-three-cut comparison with displacement gcd greater than three. [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/_index|Small-gcd first tests]] pass on the stated finite domains. This does not supply a uniform selector or place all ordinary flat cycles in its domain.
