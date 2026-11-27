---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/finite_witnesses
title: "Exact finite original-direction witnesses"
desc: "Full-prefix pair ranks and strict prices at center and fixed Thue-Morse orders."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Exact finite original-direction witnesses

***

These are existence statements at named finite orders, not a cofinal
supplier. Each row is an exact integral polynomial kernel row; the price
uses its own actual degree and the complete original prefix as in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]].
The listed valuations are for the actual boundary polynomial evaluated
at $8/9$. A strict surplus floor $b$ means the integer inequality
$2^b5\max\|r\|_\infty3^E<2^V$.

| Family and zero-based selected rows | Degrees | Strict surplus | Boundary valuation |
| --- | --- | --- | --- |
| Center five selected 0,1 | 21,21 | $>254$ | 0 |
| Center six selected 0,1 | 32,32 | $>353$ | 1 |
| Center six expensive basis 5,4 | 22,22 | $>337$ | 2 |
| Fixed Thue--Morse six selected 0,3 | 25,26 | $>305$ | 5 |
| Fixed Thue--Morse eight cutoff 52, rows 0,1 | 52,52 | $>636$ | 3 |
| Same cutoff-52 family, rows 1,2 | 52,52 | $>636$ | 0 |
| Fully lifted original chart at Thue--Morse eight | 108,108 | $>424$ | 1 |
| Fully lifted original chart at Thue--Morse ten | 177,177 | $>607$ | 2 |
| Exact center-six selected module, explicit joint pair | 33,33 | $>349$ | 0 |

The three retained degree-52 rows have coefficient heights 32,31,39.
The last two have constant boundary determinant $-9$. They already
provide the two needed directions at this cutoff, despite the distinct
full-origin-image obstruction at cutoff 56 recorded in L9951. No
dimension claim about the entire cutoff-52 coefficient kernel is needed
to verify these three literal rows.

The degree-108 and degree-177 rows come from lifting the retained
original-chart free-coordinate witnesses by exact polynomial division.
Their full integral arrays are retained here and checked directly
against every original kernel equation. Their prices use degrees 108
and 177, not the free-coordinate cutoffs 9 and 15. No transfer estimate
or evaluated index replaces that homogenization charge.

The exact dimension-60 module is specified by all six integer equations
in the center-six asset. Its full constant-vector image has rank five;
the full dimension-66 kernel's has rank seven. Both constant boundary
images are $\mathbb Z^2$. [[theory/models_computation/burst_compression/L9970_joint_quotient_boundary_lifts/_index|the joint-minor claim]] gives the explicit unit pair and its
complete price. [[theory/models_computation/burst_compression/L9967_quantitative_origin_recovery/_index|the origin-recovery claim]] shows why attempting full-origin recovery instead
can leave the selected module even while retaining the original kernel.

The fixed degree-57 Thue--Morse order-eight origin family has free
constant determinant $-51$. Canonical origin recovery gives height less
than $2^{14}$, original point rank nine, pair rank two, and surplus
greater than 609. In contrast, canonical origin cofactors on the paid
order-six Thue--Morse family increase the coefficient height of one
corresponding row by more than 700 bits. Since
that family already has origin rank, no such canonicalization is needed.
The successful origin lemma bounds the operation; it does not require
performing an avoidably expensive operation on an already adequate family.
