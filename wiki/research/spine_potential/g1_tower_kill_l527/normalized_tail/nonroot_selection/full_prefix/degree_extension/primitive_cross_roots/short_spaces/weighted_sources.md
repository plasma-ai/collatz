---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/weighted_sources
desc: Weighted source coefficients invalidate the half-border transfer; full primitive crosses and adaptive grades repair finite algebra but not cofinal size.
tags: []
sources: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/weighted_sources

***

For a shortcut word, let e_j count even steps following j odd
steps and J_j=sum_(i<=j)e_i. The exact source coefficient is

    f_j=eta 2^J_(j-1)(2^e_j-1), J_(-1)=0,
    theta=-sum_(j>=0)f_j(2/a)^j.

It has zeros and nonuniform powers of two. The accumulated block
clock for h blocks O^(d_i) E O E^(g_i), with g_i=2, contains
8^h(2/a)^(sum_(i<=h)(d_i+1)). Dropping the factor8^h changes
the source. [[theory/g1_tower/L10761_weighted_border_transport/_index|L10761 refutes automatic integrality of the odd-symbol half-border]].
The correct border phi=(q_0,ell) remains available.

Two complete varying-depth families have blocks indexed by j>=1:
the paired family uses d_j=8+floor(log2 j), g_j=2; the four-adic
family uses d_j=8+floor(log4 j), g_j=2+popcount(j) mod2. After
removing the initial X^8 factor, their first four blocks give

    G_pair=1+6X+8X^10+48X^11+64X^20+384X^21+512X^31+3072X^32,
    G_four=1+14X+16X^9+224X^10+256X^18+1536X^19+2048X^28+28672X^29.

The initial X factor is restored in every original-bank form.
At n=ceil(T/2)+3 the complete integer contact kernels give:

| family | blocks | T,n | kernel dimension | full border behavior |
| --- | --- | --- | --- | --- |
| paired | 4 | 33,20 | 8 | q_0 identically zero; rational-function rank one |
| paired | 8 | 78,42 | 17 | q_0 identically zero; rational-function rank one |
| paired | 16 | 175,91 | 22 | q_0 identically zero; rational-function rank one |
| four-adic | 4 | 30,18 | 7 | Smith two-valuations0,11 |
| four-adic | 8 | 70,38 | 7 | Smith two-valuations0,24 |
| four-adic | 16 | 151,79 | 8 | Smith two-valuations0,52 |

These calculations use HNF with a checked unimodular transform.
They do not use individually primitive cofactors as a full kernel.
The all-odd Hadamard row budget also fails: the rows now contain
large source weights, so their actual norm must be paid.

Two repairs retain the full source. In the four-adic family, selected
pairs in the same bands have nonzero primitive cross at q=2/3 and2/5.
At 8 and16 blocks, division of complete cross content with
two-valuations26 and52 leaves an odd residual constant. At4 blocks
the Newton minimum ties; exact rational evaluation still proves
nonvanishing. A tied sufficient test is not a root.

For the paired family the exact minimal grades are13,26,70. Widening
to n=T+1-grade gives21,53,106 and specialized independent pairs.
The complete primitive residual constants are odd, but the displayed
second directions are costly. The following are certified integer
lower bounds for primitive three-map margins:

| family | blocks | selected pair margins |
| --- | --- | --- |
| four-adic | 4 | 14,15 |
| four-adic | 8 | 26,14 |
| four-adic | 16 | 46,49 |
| paired | 4 | 31,-18 |
| paired | 8 | 57,-40 |
| paired | 16 | 109,-113 |

Both three-map offset signs agree. The evidence also retains the
five-map controls, some of which have positive finite margins.
No finite sign establishes an asymptotic result. A longer compatible
prefix certifies every value valuation against the unretained tail.
Negative entries concern these witnesses, not optimal pairs or L1467.

[[theory/g1_tower/L10753_periodic_h1_source_calibration/_index|L10753 supplies fixed-word irrationality by whole-period completion]],
including the paired family. That result is a separate repair, not
a premise of the finite contact calculations here or a solution of
arbitrary source-selected contact. The live replacement
retains the true weighted coefficients, an adaptive grade, complete
phi and cross content, and full original-bank recovery. It needs a
cofinal joint size and root bound; changing variables supplies none
of those estimates.
