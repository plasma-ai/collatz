---
name: theory/g0_cycles/unit_support/L7871_ratio_rank_two_cycle_exclusion/_proof
desc: |
  Author proof with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7871_ratio_rank_two_cycle_exclusion/_proof

***

Pass to the least period, so the source states are distinct. If one
equals $1$, its orbit is the trivial odd cycle. Suppose therefore
that all exceed $1$.

Let $w_i$ be the vector of prime valuations of $n_i$. Its coordinates
are nonnegative, and its $2$- and $3$-coordinates are zero. Write $d$
for the affine dimension of these vectors. The adjacent differences
$w_{i+1}-w_i$ span the same space as the differences $w_i-w_0$:
one implication is immediate and the other follows by telescoping.
Their matrix therefore has rank $d$.

For every prime other than $2,3$, the source-ratio row is precisely
the corresponding row of these adjacent differences. Each such row
has coordinate sum zero. The prime-$3$ row is $(-1,\ldots,-1)$,
which is independent of that row space. Thus the ratio rank satisfies

\[
 r\ge d+1. \tag{1}
\]

If $r\le2$, the state valuation vectors lie on an affine line or
coincide. In the line case choose the two extreme vectors $u,v$
among this finite set. An interior vector $(1-t)u+tv$, $0<t<1$,
has a positive coordinate at every prime used anywhere in the source:
nonnegative coordinates cannot cancel. Its state would consequently
share a prime with every source state greater than one. This is
impossible, because adjacent states in an ordinary unit orbit are
coprime. Only the two extreme vectors can occur. If the vectors
coincide, there is only one state. Therefore the least period is at
most two.

For a positive two-row integer unit cycle with exponents $a,b\ge1$,
multiply the equations to obtain

\[
 9<2^{a+b}=(3+1/n_0)(3+1/n_1)\le16.
\]

Thus $a+b=4$. The three possible words and their unique rational
unit states are

\[
 (1,3): (5/7,11/7),\qquad
 (2,2): (1,1),\qquad
 (3,1): (11/7,5/7).
\]

Only the repeated trivial point is integral. The one-row equation
$(2^a-3)n=1$ also gives only $a=2,n=1$. This proves the claim.

## Integrality and controls

Nonnegative state valuations, adjacent coprimality, and the exact
unit-word integrality check are all essential to the argument.
The rational $(1,3)$ word becomes the integer offset-$7$ cycle
$(5,11)$ upon clearing. Its ratio rank is two, but it is not an
integer unit cycle. The rational word $(1,1,1,4)$ and its offset-$47$
clearing both have affine state rank $3$ and ratio rank $4$.

The negative-offset cycle $(5,7)$ has affine state rank $1$ and ratio
rank $2$, as does the multiplier-$5$ cycle $(1,3)$. Their genuine
two-cycles survive: the last unit-$3$ word classification is unavailable
for those maps. The other specified cycles have $(d,r)=(6,7)$ for
$3x-1$ through $17$, and $(2,3)$ for each $5x+1$ cycle through
$13$ and $17$. The evidence checks all these exact ranks.

The adjacent-coprime list $(5,7,25,49)$ is not a counterexample to
(1): its state valuation vectors have affine dimension two, even
though its scalar state group has rank two. The result does not
exclude source ratio rank three or higher and gives no reduction of
the whole target to the rank-two case.
