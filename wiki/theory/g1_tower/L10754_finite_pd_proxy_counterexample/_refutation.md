---
name: theory/g1_tower/L10754_finite_pd_proxy_counterexample/_refutation
desc: The seed has a single source deposit at index nine, giving exact orthogonal endpoint bases at two nonnormal orders.
tags: []
sources: []
created: 2026-10-28T19:25:00Z
updated: 2026-10-28T19:25:00Z
---

# theory/g1_tower/L10754_finite_pd_proxy_counterexample/_refutation

***

Take x=63728127 and Y=x+1. At N=10 and N=12 the source has
f_9=1 and every other f_j with j<N is zero; J_0=0. Put
s=(2/3)^9=512/19683. Thus S_(N-1)=s. Direct shortcut iteration
gives the following finite score data:

| n | L | Selected times I | Depths at those times |
| --- | --- | --- | --- |
| 5 | 11 | 2,3,4,5 | 7,6,5,4 |
| 6 | 13 | 3,4,5 | 6,5,4 |

Each listed time has score 3d_t-2t at least every later score
through L, and these are precisely the selected times in the specified
middle interval. In both cases 3^(2n)>2^L and s<100(2n).

For N=10 the partial source sums consist of nine zeros and one s.
For N=12 they consist of nine zeros and three copies of s. The
inverse-metric formula of L3899 therefore gives the quadratic forms

    Q_10(u,v)=(u-v/s)^2/9+(v/s)^2,
    Q_12(u,v)=(u-v/s)^2/9+(v/s)^2/3.

The complete image at each N is
Lambda_N={(u,v) in Z^2: Yu+v=0 mod 2^N}. At N=10 its
orthogonal basis is (-2,0),(19683,512); at N=12 use
(-8,0),(-19683,-512). Each pair belongs to the stated image and
has determinant of magnitude 2^N, so it is a full basis, rather
than a proper sublattice. Its squared lengths are respectively

    N=10: 4/9, 3^18;
    N=12: 64/9, 3^17.

For an orthogonal basis with first length smaller than the second,
every vector independent of the first has a nonzero integer second
coordinate and hence length at least the second. These are therefore
the exact successive minima. Their paid rates are

    n=5: (4/5)log_2 3 > 2/5,
    n=6: (5/12)log_2 3 > 2/5.

The second inequality follows already from log_2 3>1. Both
normal-order Hankel matrices have zero first row, since f_1 through
f_n vanish; both orders are nonnormal. Thus the witnesses refute
the proposed criterion but do not address its normality repair.

The first basis vectors have nonzero value at Y=x+1>0. Thus the
shortest original-bank nonroot squared norms are 4/9 and 64/9,
respectively. These examples refute the stronger finite second-minimum
criterion; they do not refute a small-norm assertion for the selected
nonroot vector itself.

All hypotheses concern one actual positive integer orbit, and the
metric keeps the full original source and original bank root. The
finite comparison of present-domination scores is not infinite H1.
This calculation does not purport to exclude cycles or diverging
orbits of either control map. The separate sign and multiplier
controls on L3899 remain at that theorem's stated scope.
