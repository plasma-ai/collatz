---
name: theory/models_computation/ordered_phase_cover/L11001_forced_zero_collisions/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L11001_forced_zero_collisions/_proof

***

## Counting the exact restricted filters

Use [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|the complete band polynomial]].
Each coefficient of a twisted shift Y^jP is in {1,1/2,1/4}.
After multiplying by four, sums of k distinct shifts have integer
coordinates between k and 4k, so on L coordinates there are at most
(4k+1)^L=513^L patterns. For n>=36,

\[
\binom r{128}\ge(r/128)^{128}
\ge2^{128(n-7)}>2^{100(n+1)}>513^L.
\]

The binomial inequality follows termwise from
(r-i)/(128-i)>=r/128 for 0<=i<128. Thus two distinct subsets agree
on W. Their nonzero difference Q has the claimed coefficient bound.
The spatial ring is a field: the reciprocal of 2Y^r-1 is X^r-2,
irreducible by Eisenstein at two. Hence PQ is nonzero in this ring.
This fact says nothing by itself about its integer compression.

## Compression and forced zero

Let H=4PQ after reduction modulo Y^r=1/2. Its integer coefficients
have absolute value at most 8k. The first L temporal positions vanish.
Place all remaining positions in the arc beginning at time s=L,
and use span r-L (an upper bound). Define

\[
N=\sum_{j=L}^{r-1}H_{Aj\bmod r}
3^{r-L-(j-L)}2^{\lfloor jA/r\rfloor-\lfloor LA/r\rfloor}.
\]

All exponents are nonnegative. Modulo the original D this is a unit
multiple of 4P(Y)Q(Y). Since D divides the ordinary C_0, it divides N.
The floor error is less than one; with delta=A-r log_2(3)>0,

\[
|N|<16kr3^{r-L}2^\delta,
\qquad
|N|/D<8368k r^{143/10}/3^L.
\]

The second comparison uses precisely
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's qualified measure]] and
1-2^{-delta}>1/(523r^{133/10}), which follows directly from ln(2)>69/100,
1-exp(-u)>u/(1+u), and 1+360/(69/100)<523. This is the same elementary
normalization used in the one-interval bound.
It is below one: 8368*128<2^21, 3^10>2^15, r<2^{n+1},
and (7/10)(n+1)>21 for n>=36. Thus N=0.
The assertion applies to every such subset collision, not just the pair
supplied by pigeonhole.

## Exact nonvanishing gap

Spatial nonzero does not imply compressed nonzero. At r=17,A=27,t=10,
P=sum Y^q and Q=2(1-Y)(2-3Y^t) give PQ=2-3Y^t in the twisted ring.
Its two temporal terms compress to 2*3-3*2=0, although the spatial
polynomial is nonzero and has a long empty window.
This Q has coefficients of magnitude six and is not a counterexample
to the restricted {-1,0,1} consumer. The latter remains unproved.
The [[research/models_computation/ordered_phase_cover/evidence/_index|first test]] constructs 10719 small signed
subset collisions across 24 complete band profiles; none compresses to
zero, but this finite test supplies no universal nonvanishing theorem.

One would need at least one nonzero compression in the restricted class,
or a construction of a smaller positive ordinary unit cycle from the
entire zero family. Neither is known here. Even such a large-period result
would leave the finite range r<2^36 and all wider-height sources.
