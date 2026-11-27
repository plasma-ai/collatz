---
name: research/g0_cycles/shared_integer_values/cyclic_transport/finite_tests
desc: >-
  Exact finite support for the open two-lap supplier, sparse all-valuation
  absences, and complete algorithms with explicitly bounded scope.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# research/g0_cycles/shared_integer_values/cyclic_transport/finite_tests

These are author-recorded finite computations. They test the
[[theory/g0_cycles/L2483_two_lap_cone_supplier/_index|open two-lap supplier]]
and proposed stronger variants, not the universal integer-cycle statement.
The [[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|evidence
entry point]] regenerates every table below from exact inputs.

## The complete small-word domain

Enumerate words up to cyclic rotation, require primitivity and 2^E>3^K,
and use exponents 1..4 for K<=4 and {1,2} for 5<=K<=8.
There are 105 words. Start at a minimum and enumerate every subset of
two actual laps. The only word with no comparable gap in (0,1) is
(2), the fixed point one. Exactly 28 of the 105 sources have every
value greater than one, and all 28 pass. The other nontrivial words
are not evidence for the difficult above-one domain: a value below one
already supplies an empty-versus-singleton comparison.

Whole-chain surplus H-1>W is strictly stronger than a single
comparable gap below one. The following two-lap sets, from phase zero,
fail the former and satisfy the latter:

| Word | Maximum chain height H | Full subset-sum width W | Smallest comparable gap |
| --- | ---: | ---: | ---: |
| (1,1,3) | 20 | 198/5 | 1/5 |
| (1,2,2) | 20 | 178/5 | 1/5 |
| (1,1,2,2,2) | 86 | 4466/13 | 1/13 |
| (1,2,1,2,2) | 106 | 4298/13 | 6/13 |

These failures motivate the direct comparable-pair supplier. They do not
justify a lower bound on the full two-lap order for arbitrary words.

## Complete sparse absence domains

For the retained 15,601-state word, allow subsets of size at most three
from each specified actual prefix, including the empty subset. Search all
comparable pairs of these subsets at every binary and ternary valuation.

| Initial phase | Prefix length | Number of subsets | Cone detector of subunit core |
| ---: | ---: | ---: | --- |
| 1000 | 108 | 210043 | None |
| 9476 | 111 | 228032 | None |

This permits both balanced and unbalanced comparisons of the allowed
subsets. It does not test larger subsets, different windows, or comparisons
outside the affine cone. The two-lap eight-occurrence certificate uses
four occurrences per subset and is outside these failed domains.

## Exact algorithms

Sort subset points by their distinct slope numerators U. A longest
nondecreasing subsequence of V gives the maximum chain height.
For a minimum comparable gap, sweep the same order and use a Fenwick
maximum over V to retrieve the largest value numerator among preceding
points with forcing coordinate at most the current one. Its difference
is the smallest positive gap ending at that point. Separate residue
buckets give the same query under a fixed modulus.

For all smooth moduli, use compressed residue tries. At a binary split
of depth a, two colors indicate the next digit, so any opposite-color
pair has exact binary valuation a. Inside that node, a ternary trie
tests common prefixes of depth b. Opposite-color dominance queries
minimize the positive gap among comparable pairs. A numerator gap
d<q 2^a 3^b is a certificate. If no comparable opposite-color pair
exists in a node, none exists in a subclass. Otherwise descend to the
next ternary split and then to the binary children as needed.

Every putative qualifying pair appears at its unique binary split and
its common ternary prefix. At that node the queried minimum is no larger
than its gap, and therefore produces a certificate there or earlier.
There is no valuation cap. Equal numerical values cannot be strictly
comparable, so their terminal node is safely discarded. All subset masks
are retained, so every positive result identifies actual occurrences.

The denominator is required to be coprime to six. The checked domain
uses exact integer arithmetic, with installed GMP acceleration for large
integers. The evidence compares 160 small trie searches and 640 dominance
minima with exhaustive pair enumeration, and 40 chain heights with
quadratic dynamic programming. It checks valuations through exponent
10000. These are author checks, not independent review.
