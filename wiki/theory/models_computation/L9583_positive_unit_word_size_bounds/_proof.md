---
name: theory/models_computation/L9583_positive_unit_word_size_bounds/_proof
title: "Proof of L9583"
desc: "Word numerator bounds, effective power separation, and product closure give the complete size estimates."
tags: []
sources: []
created: 2026-10-28T03:18:55Z
updated: 2026-10-28T03:18:55Z
---

# Proof of L9583

***

This is the author proof of
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]].
Write F_w(x)=(Ax+B)/Q. If the odd letters occur at
0<=t_0<...<t_(k-1)<=p-1, then

    B=sum_(j=0..k-1) 3^(k-1-j) 2^(t_j).

Each t_j<=p-k+j, hence B<=2^(p-k)(3^k-2^k). The same bound
holds after every rotation. A positive fixed point gives D=Q-A>0;
all rotated fixed points therefore satisfy

    M<=2^(p-k)(A-2^k)/D.                         (1)

There is no positive fixed cycle with k=0.

## Power separation and maximum

Put Lambda=log(Q/A)>0. The stated interface of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives

    Lambda>log(2)/(360 k^(133/10))>1/(540 k^14).

Here log(2)>2/3 follows from its positive atanh series, and
k^(133/10)<=k^14 for k>=1. Thus

    D=A(exp(Lambda)-1)>A/(540 k^14).              (2)

For 2<=k<=102, choose the smallest integer p with 2^p>3^k:
p is the bit length of 3^k. The evidence checks, for every such k,

    2^k(2^p-3^k)>=3^k.

The smallest ratio is 40/27 at (p,k)=(5,3). Larger p only
increases D. For k>=103, the exact comparisons

    2^103>540*103^14,      21^14<2*20^14

show that 2^k>540 k^14: the ratio 2^k/k^14 increases for k>=20.
Combining with (2) proves D>=(3/2)^k for all k>=2. Then (1) gives

    M<=Q(1-(2/3)^k)<Q.

For k=1, D>=1 and (1) gives M<=2^(p-1)/D<Q. Finally, (1) and
(2), with A-2^k<A, give M<540 k^14 2^(p-k) for all k>=1.

## Minimum

Multiplying the branch ratios around the cycle gives

    Lambda=sum_(odd phases n) log(1+1/(3n))
          <=k log(1+1/(3X))<k/(3X).              (3)

Since log(1+D/A)>D/Q, equations (2)--(3) and the preceding stronger
separation for k>=2 give

    X<kQ/(3D)<=k(1+2^k)/3,     k>=2.

The inequality 2k(1+2^k)<3^(k+1) holds at k=2. Its left side grows
by a factor less than 2(k+1)/k<=3, while the right side grows by 3;
it therefore holds for every k>=2. Hence 2X<3^k. When k=1, the
minimum rotated numerator is 1, so X=1/(2^p-3)<=1 and the same
conclusion follows.

For X<2^k, the finite check for each 1<=k<=127 is

    Q(3*2^k)^k>3^k(3*2^k+1)^k,                 (4)

again at the least admissible Q. If X>=2^k, product closure would
give Q/A<=((3*2^k+1)/(3*2^k))^k, contradicting (4).
For k>=128, equations (2)--(3), or directly the lower bound for
Lambda, imply X<180 k^15. The exact comparisons

    2^128>180*128^15,      23^15<2*22^15

give 180 k^15<2^k for all k>=128, because 2^k/k^15 increases
for k>=22. This closes the second finite/tail split.

No step assumes that X, M or the individual phases are integers.
The unit additive constant and the literal cyclic product are essential.
The argument does not assert these same bounds for 3x-1 or 5x+1.
