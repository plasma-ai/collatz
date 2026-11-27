---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/window_covering
desc: "Multiple-cut window inequalities and exact covering examples, with their common-radius obstruction."
tags: []
sources: []
created: 2026-10-27T08:25:00Z
updated: 2026-10-27T08:25:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/window_covering

***

At high cut $u$, let $L_u$ be the shortest prefix of high flags distinguishing all copy rows. A pair agrees on the first $L_u-1$ flags. The outgoing odd-residue argument then gives

$$A_u+\cdots+A_{u+L_u-1}<\log_2 R_u.$$

Original primitivity and the full-copy radius bound require $L_u\le h-1$. All windows refer to the same cyclic flag word; rows cannot be chosen independently across cuts.

A reusable six-column observation is the following. With four rows and six positive stretch totals, some member of each pair of complementary three-stretch windows has total at least $b/2$. If each such window needs two-flag tags to distinguish all four rows, both of its first two columns are balanced, with two zero flags. Three distinct edges of a six-cycle touch at least four columns, so at least eight of the 24 flags are zero. Thus a source requiring at least nineteen reversals cannot have those conditions simultaneously. The transport proof in L2347 covers the actual six-high-letter sources without requiring this separate window hypothesis.

For seven columns, the following exact covering examples are useful. Each row gives window lengths $L$, nonnegative weights $d$ of sum one, and a lower bound $q$ on the total weight covering each stretch. Thus some window has total at least $qb$ for every positive choice of stretch totals.

| $L$ | $d$ | $q$ |
|---|---|---|
| 3,3,3,3,3,3,2 | 1/5,1/5,0,1/5,1/5,0,1/5 | 2/5 |
| 3,3,4,4,3,2,2 | 1/2,0,0,1/2,0,0,0 | 1/2 |
| 4,4,3,2,3,3,2 | 1/2,0,0,0,1/2,0,0 | 1/2 |
| 4,4,3,3,3,2,2 | 1/2,0,0,0,1/2,0,0 | 1/2 |
| 5,5,4,3,2,2,2 | 0,1/2,0,0,0,0,1/2 | 1/2 |

These five finite covering identities are direct rational comparisons. No assertion here says every source profile dominates one of them; the complete seven-high-letter exclusion is instead supplied by [[theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_index|the retained reset certificate]]. The common-radius method meets an exact obstruction at eight columns: [the positive-weight relaxation](relaxations.md) keeps all required windows below $251/750$ of the total. Actual forcing transport is the additional information used to pass that obstruction.
