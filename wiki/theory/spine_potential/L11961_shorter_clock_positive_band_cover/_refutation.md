---
name: theory/spine_potential/L11961_shorter_clock_positive_band_cover/_refutation
desc: "Complete author argument for L11961 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# theory/spine_potential/L11961_shorter_clock_positive_band_cover/_refutation

***

In fact every such dominating mixture has coefficient total at least
(3/2)^q>1. Put r=3/2 and Y=2*3^K-1. The source E=2^(K+1)-1 has
K initial odd steps and reaches Y. It is the only source of B_K
there: a source with o<K has horizon image below 2*3^o, by L11959.
Consequently

```text
A=(P_q^K beta_K)(Y)=2^(-K)r^(qK).                         (1)
```

A length-ell predecessor with o odd steps at positions
0<=i_1<...<i_o<ell satisfies

```text
x=2^ell Y/3^o - sum_(j=1..o)2^i_j/3^j.
```

The subtracted sum is at most
2^(ell-o)(1-(2/3)^o)<2^(ell-o). Thus, writing C_o=2^ell Y/3^o
and D_o=2^(ell-o), all such ordinary predecessors lie in
I_o=(C_o-D_o,C_o], with at most D_o integers. This is an upper
enlargement; invalid parity or odd-predecessor guards are never used
as lower mass. Since ell<K, D_o/C_o=r^o/Y<=1/5. Adjacent intervals
satisfy inf I_(o-1)/sup I_o=3-2D_o/C_o>=13/5>2. One dyadic band
can therefore meet at most one of these intervals.

For x in B_J, 2^(-J)<=2/x<2/(C_o-D_o). Its entire backward mass is
therefore bounded by

```text
(P_q^ell beta_J)(Y)
 <= 2 r^o (3^o/2^ell)^q/(Y-r^o)
 <= 2 r^((1+q)(K-1))/(Y-r^(K-1)).                         (2)
```

Here first increase o to ell and then ell to K-1; each positive
factor increases. Dividing (2) by (1) gives at most

```text
r^(-(1+q)) / [1-(1+r^(K-1))/(2*3^K)] <= r^(-q),
```

because the bracket is at least 2/3. Every term of the proposed cover
obeys this same strict loss at the actual positive image Y. Summing
nonnegative coefficients and demanding domination of A proves that
their total is at least r^q.

Exact finite checks enumerate every guarded positive predecessor for
K=1,2,4,8,9,12,16,20,24,28,32. The even predecessor is 2y; the odd
one (2y-1)/3 is admitted only for y=2 mod 3. At q=1/4 every band's
ratio to A has fourth power at most 2/3. The observed maximum is 1/24
in these finite domains; that sharper value is not asserted universally.

This refutes only positive fresh-band pointwise covers with strictly
shorter clocks and contracting total. It does not refute comparison
against the actual futures, signed telescoping, longer clocks, or a
different source law. The family uses actual positive integers and
their original prices, not negative or 2-adic counterexamples.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
