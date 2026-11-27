---
name: theory/spine_potential/L1560_excess_conductor_bank_census
desc: Signed-cycle banks give exact extra-conductor joins; a complete finite source census excludes the all-odd excess-stem simplification.
tags: []
sources: []
id: L1560
statement: |
  Let U=110 and let a be the first-entry literal shortcut 3x-1 word
  from M to 5, with 2r odd symbols and length 3r+d. Then M>=5,
  d>=0 and M-1<=4*(9/4)^d. For every positive literal source n
  of U^j, j>=r, the bank B=2^d(n+5)-M is a positive integer,
  F_a(B)=F_(U^r)(n), and if h>=1 and 3^h divides B+1, the
  positive integer m=2^h(B+1)/3^h-1 has word 1^h a U^(j-r)
  to T^(3j)(n), with relative clock 3^h/2^(h+d).
  For the 1000 positive unit sources n<=12000 starting with U,
  at the end of the maximal initial U run, exactly 449 have a
  unit improving head of this all-odd excess-stem form, while
  exactly 494 have any unit improving head. The minimum numbers
  of even steps before the last excess odd step are respectively
  1,2,4,7 at n=1435,3379,1211,8539, over all incoming word lengths.
status: proved
tier: 0
depends_on: [L1554]
created: 2026-10-27T10:30:00Z
updated: 2026-10-27T10:37:35Z
---

# theory/spine_potential/L1560_excess_conductor_bank_census

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1560_excess_conductor_bank_census/_proof|_proof]]: A shifted signed potential bounds banks, positivity bounds every improving source, and complete finite traces decide the retained stem comparison.

***

The [proof](_proof.md) gives finite bounds for a complete comparison
at each stated source. The restriction is the initial excess stem,
not a fixed bound on the whole incoming word.

**Dependency roles.**
[[theory/spine_potential/L1554_all_length_capped_optimal_family/_index|L1554]]
supplies pure-\(U\) optimality when the head has no more odd symbols
than the original prefix. It is used to force a strictly positive
excess odd count in the unrestricted head census. It remains at
author-recorded standing.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|complete finite evidence]]
enumerates the analytically bounded banks, then independently within
the author calculation enumerates every possible improving unit source
and completes its forward orbit. The two enumerations agree exactly
on the zero-even-stem class. A timeout or nonterminal repeated cycle
is a failed obligation, not an omitted source.

## Roadmap

The all-odd excess-stem proposal is incomplete. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/banks|arbitrary-stem repair]]
contains explicit one-, two-, four- and seven-even examples; its
universal original-source supplier remains open.
