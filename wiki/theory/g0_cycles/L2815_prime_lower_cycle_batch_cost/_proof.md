---
name: theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_proof
desc: "Minimum-coordinate reduction of all lower native periods and exact adjacent-merge costs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_proof

***

Let p=186793 and d=13p=2428309. The source word has length 15, total 24,
determinant d, primitive period 15 and maximum 2188171493. These literal
facts are evaluated exactly, not inferred from counts alone.

## Complete lower-period reduction

Trial division through 432 proves p prime. For any positive native integer
cycle of primitive period k and exponent sum a, multiplication of the rows
gives

\[
 2^a=\prod_i(3+d/X_i)<2^{22k},
\]

because X_i>=1 and 3+d<2^22. For every 1<=k<=14 and 1<=a<22k the
retained exact modular calculation finds 2^a!=3^k modulo p. Hence the
target determinant is prime to p. From D*X_i=d*C_i, p divides each X_i.
Dividing all phases by p gives an integer forcing-13 cycle with the same
literal exponents. This uses the full native integer hypothesis. A rational
cycle with an unrelated denominator is not covered.

For a positive integer forcing-13 cycle of primitive period k, let n be
its minimum and a_k the least integer with 2^a_k>3^k. Positivity gives
2^a>3^k, while each factor 3+13/X_i is at most 3+13/n. Therefore

\[
 2^{a_k}n^k\le(3n+13)^k.
\]

The ratio on the right after division by n^k is strictly decreasing in n.
Exact integer binary search gives the following greatest possible n under
this necessary inequality. Each bound is checked at n and n+1.

| k | a_k | Upper bound on minimum n |
| --- | --- | --- |
| 1 | 2 | 13 |
| 2 | 4 | 13 |
| 3 | 5 | 74 |
| 4 | 7 | 35 |
| 5 | 8 | 413 |
| 6 | 10 | 74 |
| 7 | 12 | 46 |
| 8 | 13 | 153 |
| 9 | 15 | 74 |
| 10 | 16 | 413 |
| 11 | 18 | 119 |
| 12 | 20 | 74 |
| 13 | 21 | 203 |
| 14 | 23 | 105 |

For each k, follow every odd seed up to its bound for at most k exact odd
steps. Any k-cycle appears starting at its minimum. Intermediate values
are unrestricted. Deduplicating by primitive cyclic word leaves fixed
points 1 and 13 and precisely the seven words in the table below. This
is a complete finite calculation because the minimum bound is proved for
every possible cycle in the domain; it is not an empirical height cutoff.

## Reach and optimality

Every nonconstant lower native target consequently has actual primitive
period 5. Each pair merge reduces presented length by exactly one. A
presentation of a period-five target has length divisible by 5, so below
15 it has length 10 or 5. At least five merges are necessary, even with
unrestricted signed clocks and no target-height bound.

Apply the complete ordered-partition test of
[[theory/g0_cycles/L2814_signed_clock_batch_rewrite/_index|L2814 to one- and two-copy target words]].
The target v^2 has determinant
(2^8-3^5)(2^8+3^5)=13*499 and carry 499*C_v. Its repeated factor 499
cancels intrinsically. Its actual cycle is still the primitive five-cycle.

| Primitive word v | Maximum after normalization by 13p | Minimum merges with r>=0 | Minimum with signed r |
| --- | --- | --- | --- |
| (1,1,1,1,4) | 1121/13 | 5 | 5 |
| (1,1,1,2,3) | 797/13 | 5 | 5 |
| (1,1,1,3,2) | 905/13 | 5 | 5 |
| (1,1,2,1,3) | 665/13 | 10 | 5 |
| (1,1,2,2,2) | 653/13 | 5 | 5 |
| (1,1,3,1,2) | 761/13 | 10 | 5 |
| (1,2,1,2,2) | 557/13 | 5 | 5 |

For example, the original source's contiguous block lengths
(2,1,1,2,3,1,1,1,1,2) emit (1,1,1,2,3)^2 in five nonnegative-clock
merges, with total removal 8. The two failed nonnegative-clock double
presentations become reachable using (1,1)->3, a clock insertion r=-1.
The evidence retains a source rotation, target rotation, complete block
partition and literal forward/inverse trace for each admitted case.
All rational intermediates are positive; only the complete final target
is required to be native integer.

Every one-copy target is reachable. When the exhaustive partition test
rejects its two-copy word under r>=0, no presented length between 10 and 5
can realize period 5. This proves the two costs of ten. Signed-clock
five-merge witnesses and the preceding lower bound prove sharpness for
all seven.

Each primitive word has counts (5,8), determinant 13 and carry prime to 13.
Thus the native cycles are integer because their forcing is 13p, but their
unit-normalized conductors remain exactly 13. No full ordinary target
cancellation is supplied by this theorem.
