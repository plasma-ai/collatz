---
name: research/g0_cycles/trace_integrality/source_descent/finite_tests
desc: "Complete finite source-height, rotation, smoothing and window tests, with exact domains and control qualifications."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_descent/finite_tests

***

The [[research/g0_cycles/trace_integrality/source_descent/evidence/_index|executable
evidence]] regenerates all counts below. The small-source domain is exactly
the 3506 primitive necklaces with 2<=K<=9 and 3^K<2^A<4^K. Each is
scaled by b=D/gcd(D,rho_e) to make a positive integer 3x+b source.
This is not every cycle of every changed-forcing map with these periods,
and contains no nontrivial ordinary 3x+1 source.

## Height and rational smoothing

All 3506 canonical height vectors satisfy the positive-letter constraints.
Exactly eleven sources are narrow; their forcing absorbs the entire
determinant, as L2636 predicts. The other 3495 have strict rational
maximum descent, of which 3270 are integral in their changed-forcing maps.
Among the 164 descents with residual E>7, ten are integral.

Iterated rational smoothing takes 4923 strict moves over these sources,
at most three for any input in this finite domain. Every terminal
primitive word and its reduced denominator is checked. In 174 moves
neither successive denominator divides the other. The word
(1,1,1,3,1,3) changes denominator from 59 to 5 in its first move.
No integer-preservation conclusion follows from real smoothing.

The adjacent-intercept carry identity and complete carry gcd are also
checked on all 4385 coprime pairs 1<=t<K<=120, independently of the
small-source enumeration. The uniform result is the written proof.

| Source | Nonzero feasible bounded heights, when directly counted | Integral certified descents |
|---|---:|---:|
| 3x-1 through 5 | 0 | 0 |
| 3x-1 through 17 | 13 | 0 |
| 5x+1 through 13 | 4 | 1 |
| 5x+1 through 17 | 1 | 0 |
| 181x+1 through 27 | 4 | 1 |
| 181x+1 through 35 | 1 | 0 |
| 3x+233 | 1 | 0 |
| 3x+499 | 1 | 0 |
| 3x+191 | finite graph completes the height family | 0 |
| 3x+251 | finite graph completes the height family | 0 |
| 3x+277 | finite graph completes the height family | 0 |
| 3x+2617 | 1 | 0 |
| 3x+137264267 | 63 | 12 |

For every control with maximum M<10^6, the checker constructs the entire
literal graph of odd positive states below M, discarding escaping edges,
and extracts every cycle. Each vertex is evaluated once; there is no
step-limit cache. Among cycles whose repetitions have the source counts,
each phase determines its height profile uniquely up to a constant;
normalize its minimum to zero and check all bounds. This exhausts the
height family without enumerating its potentially enormous Cartesian box.
All direct small counts agree. The largest graph has 159525 vertices.
For the period-18 source above the graph cap, direct enumeration completes
all 64 feasible vectors including zero. No control is left truncated.

The 191, 251 and 277 graphs have no smaller-maximum same-cell cycle at
all. This says nothing about smaller periods at larger maximum. In
particular the [[research/g0_cycles/trace_integrality/controls|older rank
certificates]] still distinguish global leastness from the 251 source's
leastness only in the class min>=3b.

## Rotation suppliers

Exactly 196 small sources admit an interior integer word on a segment
joining the source to one of its rotations. There are 1505 candidates,
804 with two-level profiles, and 1432 integral changed-forcing targets.
The sufficient source law supplies 789. Restricting to E>1 leaves
125 candidates, 52 integral targets and 39 supplied by that law.
Every candidate is checked for rational maximum descent, whole-modulus
closure, literal forcing, and original rank when integral.

The source-derived nonunit controls are 5x+1 through 13 descending to
the cycle through 17, and 181x+1 through 27 descending to the cycle
through 35. The latter two smaller cycles have primitive residual
order and do not descend by the same segment construction. The five
named changed-forcing rank controls have no interior rotation lattice
word, so they are not successes of this sufficient law.

For the literal source e=(31,31,1^75), with forcing D/331, all 2204
interior rotation words fail integrality. Fifty-eight candidate records
come from two-level profiles and retain order 30. The exact prime-order
test through 100000 finds only p=331 with coprime orders
ord_p(2)=30 and ord_p(3/2)=11. These finite observations support the
coprime-control discussion in L2638; they do not manufacture an
ordinary source. The separate arithmetic control E=49,H=21,h=3,W=1
checks that modulo-seven cancellation does not replace modulo 49.

## Coupled proper windows

All phases and proper lengths 2<=t<K are tested, with every closing
exponent in the complete positivity/integer-anchor bound. The checker
tests the same integer q against every source row and the all-phase
interval. Fixed targets are counted separately from nonfixed returns.

| Multiplier-three forcing b | Windows | Singleton source-box intervals | Bounded k | Nonfixed returns |
|---:|---:|---:|---:|---:|
| 233 | 48 | 0 | 404 | 0 |
| 499 | 80 | 3 | 778 | 0 |
| 191 | 528 | 432 | 4884 | 0 |
| 251 | 2400 | 1950 | 26060 | 0 |
| 277 | 3843 | 3516 | 40003 | 0 |
| 2617 | 63 | 0 | 767 | 0 |
| 137264267 | 288 | 0 | 8272 | 17 |

Sixteen of the last seventeen returns lie inside the source height box;
one has larger maximum and still lowers primitive period. It is retained.
The negative-forcing source through 17 has 35 proper windows, 42 bounded
closing choices, nineteen singleton source-box intervals, and seven
nonfixed returns, all in the height box. The source through five has no
proper window of length at least two. Negating their rows checks the
corresponding negative ordinary 3x+1 cycles. Both 5x+1 and both 181x+1
controls are also retained; the 5x+1 windows can return its nonfixed
cycle through one, not an ordinary 3x+1 example.

## Descriptive comparison populations

For the 3506 sources, all positive bounded proper windows with the fixed
word (2,...,2) removed divide into the following disjoint classes. Set
g=gcd(Delta',b) and E=Delta'/g. The comparison fixes prefix length and
sum, closing exponent, and forcing, then counts compatible carries.
These are correlated deterministic populations, not stochastic trials.

| Class | Windows | Integral | Prefix expectation |
|---|---:|---:|---:|
| E=1 | 16705 | 16705 | 16705 |
| g=1,E>1 | 2829202 | 0 | 0 |
| g>1,1<E<512 | 91417 | 2261 | 958313/420 |
| g>1,E>=512 | 211988 | 17 | 59111/3465 |

Conditioning the comparison also on b*r>=Delta', the same bound used
to admit observed candidates, changes the low partial expectation to
191671/84. The high expectation is unchanged. Bins by E alone must
not be added to the unabsorbed g=1 class: those populations overlap.

For same-multiset swaps that exclude the source necklace, a comparison
population with H integral words among N words must exclude the K
guaranteed source rotations, giving (H-K)/(N-K). In factors E=5,7,
577 of 1826 swaps succeed against total expectation about 345.478765;
for E>=8, 65 of 3706 succeed against about 135.175226. The exact
fractions are recomputed and checked. At E=19 alone, 21 of 138 succeed
against 511/41, so even the empirical universal statement that every
nonunit factor shows no excess is false. None of these comparisons
rules out a stronger source-conditioned selector.
