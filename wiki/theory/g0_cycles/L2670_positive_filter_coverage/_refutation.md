---
name: theory/g0_cycles/L2670_positive_filter_coverage/_refutation
desc: "Complete positive-filter coverage fails on actual paired integer sources, while signed full-determinant repairs remain possible."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:09Z
---

# theory/g0_cycles/L2670_positive_filter_coverage/_refutation

***

The statement is false for changed forcing. Two sources are defined
unambiguously by their cyclic lists of tail lengths:

| Tails | K | A | D | b | Source maximum |
| --- | ---: | ---: | ---: | ---: | ---: |
| (2,2,2,2,2,5,5) | 34 | 54 | 1337216809815415 | 267443361963083 | 121339368002827339 |
| (2,3,4,5,6) | 30 | 50 | 920008774747975 | 36800350989919 | 474609512712287 |

For each, form e by concatenating 11 2^t. Every state is exactly
b*rho_3(rot_i e)/D, a positive odd integer. The primitive periods
are the displayed K. Their E=D/gcd(D,b) are respectively 5 and 25.

[[theory/g0_cycles/L2668_virtual_filter_descent/_index|L2668's union law]]
makes the finite exclusion exhaustive for all nonnegative coefficients.
Rotate any supported shift to zero. Then the target ones must be a
union of translates of the source's second-one set Z, contain Z,
and have size 2|Z|. Starting at Z, adjoin every translate whose union
has size at most 2|Z|; every possible positive target occurs this way.
Its word is fixed by that union. The virtual forcing is regular on
both sources, checked by its exact polynomial gcd with Y^K-2^A.
Each candidate therefore has a unique full polynomial quotient.
Check its coefficient signs and actual target admission and rank.
There is no coefficient range or support truncation.

The first source has 121 partial and 67 complete unions; the second
has 30 partial and 10 complete unions. Each has six anchored positive
filters, of which exactly two are integral. Those two are rotations;
the other four are nonintegral, not merely uncertified. Thus neither
source admits an integral strict positive-filter descent.

The exact algorithm and all fixed inputs are retained in
`segment_filters/evidence/util/positive_cone.py` under the research owner.
Its entry point rebuilds both complete families, verifies every source
row, checks actual literal cycles, and compares the exhaustive counts.
This is an author-recorded finite counterexample, not independent review.

This refutes only the displayed changed-forcing statement. It neither
refutes an ordinary b=1 supplier nor excludes signed filters. In fact the
K=34 source has a full-D-safe signed target word

```text
(1,1,2,2,1,1,2,2,1,1,2,2,2,1,2,1,2,
 1,2,2,2,1,1,2,2,2,1,2,1,2,1,2,2,2)
```

of rank (34,78765239576691403). The unique full quotient has all
34 coefficients nonzero, fourteen negative, and satisfies the full-D
localization criterion. Both its forcing and actual cofactor identities
are replayed. The [[research/g0_cycles/trace_integrality/segment_filters/positive_cone|complete positive-cone account]]
also records the two representations of this single cycle and the K=30
failure of the ten union-derived signed candidates.
[[theory/g0_cycles/L2672_signed_prefix_filter_repair/_index|L2672's two-prefix-change construction]]
repairs that period-30 source outside every such union, at target rank
(30,464943055472735). Both signed repairs leave the displayed
nonnegative-class refutation intact.
