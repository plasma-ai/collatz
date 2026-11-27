---
name: theory/g1_tower/L3101_convex_zero_gap_phase_bound/_proof
desc: |
  Convex first-zero offsets bound equal-valuation positions and hence
  constant weighted deposit sums, with a sharper argument for positive pairs.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3101_convex_zero_gap_phase_bound/_proof

***

Let the zero positions be $z_0<z_1<\cdots$ and the first macro begin at
$t$, with its first zero $z_b$. Since every macro has exactly $q>0$ zeros,
its first-zero offset is

$$
f_j=z_{b+jq}-t-jL.
$$

Each difference $f_{j+1}-f_j$ is a sum of $q$ consecutive zero gaps minus
$L$. The strict increase of those gaps makes these differences strictly
increase. Thus $(f_j)$ is a strictly convex integer sequence. In the
deposit $E_j$, the first zero contributes the unique term of least dyadic
valuation, with odd coefficient a power of $a$. Hence
$v_2(E_j)=f_j$.

For any fixed positive lag $m$, the difference $f_{j+m}-f_j$ strictly
increases in $j$: it is the sum of $m$ successive strictly increasing
first differences. Also a strictly convex sequence attains a specified
value at most twice, since a third equal value would contradict strict
convexity between the first and last positions.

## Fixed signed phases

The valuation of term $b_hE_{j+hk}$ is
$v_2(b_h)+f_{j+hk}$. For two distinct phases, the difference of their
valuations strictly increases or strictly decreases with $j$. It can
vanish at most once. Therefore at most $\binom r2$ values of $j$ have
a tied least valuation among the $r$ terms.

At every other $j$ the unique least valuation equals the valuation of
their sum. If $C=0$, a unique least valuation is impossible, giving
$k\le\binom r2$. If $C\ne0$, a phase attaining the unique minimum has
valuation $v_2(C)$. For each phase this happens at most twice by strict
convexity. Thus at most $2r$ additional positions occur, proving
$k\le2r+\binom r2$. This argument permits negative weights and does
not bound their sizes.

## Unweighted pairs

The case $k=1$ needs no argument. Suppose $k\ge2$ and
$E_j+E_{j+k}=C$ for $0\le j<k$. The difference $f_{j+k}-f_j$ strictly
increases, so at most one pair has equal offsets.

If such a pair has common offset $b$, the positivity of the deposits gives
$v_2(C)>b$. There is an interior offset strictly below $b$ between its
two positions. Its pair is not the equal pair and has unequal offsets;
the valuation of its sum is therefore their minimum, at most that
interior offset. This contradicts $v_2(C)>b$.

Every pair consequently has unequal offsets and minimum $v_2(C)$.
Distinct pairs use distinct occurrences of this value in the strictly
convex sequence. There are at most two such occurrences, so $k\le2$.

This is a positional theorem about words. It neither asserts an ordinary
integer realization nor excludes arbitrary variable-phase relations.
Its proof works at every odd multiplier in the statement and for either
carry sign, because the deposits here are unsigned.
