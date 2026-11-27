---
name: theory/models_computation/L5114_transient_burst_block_occupation/_proof
title: "Proof of L5114"
desc: "Binary reserve consumption and a dyadic source sum bound all uninterrupted local occupation."
tags: []
sources: []
created: 2026-10-26T09:44:12Z
updated: 2026-10-26T09:44:12Z
---

# Proof of L5114

## Actual quotient edges

For n+1=2^k3^s v, the k consecutive odd shortcut steps end at
3^(k+s)v-1. Removing every factor of two gives its next odd integer.
Thus the fiber of (j,v) is the finite set
2^i3^(j-i)v-1, 1<=i<=j, and all its members have the same next
burst. This proves that Q is the stated exact quotient. The root fiber
is the singleton {1}.

## Lowest-layer residence

A state (1,v) has the single odd representative 2v-1. If its next
state is (1,u), write ell=v_2(3v-1)>=1. Then

\[
 u=\frac{3v+2^\ell-1}{2^{\ell+1}},\qquad
 u-1\le\frac34(v-1).                                    \tag{1}
\]

Every nonroot unit in this layer is at least five. After r kept edges,
therefore, 4<=(3/4)^r(v-1). The number of visited states is at most
1+log(v)/log(4/3), hence at most 1+3 log_2 v, since
(4/3)^3>2. In particular every such path ends.

## Constant higher-layer expansion

For j>=2 put c_j=3^j-2^(j+1)>0 and D_j(v)=c_j v+1. A kept
edge has

\[
 u=\frac{3^jv+1}{2^{j+1}},\qquad
 D_j(u)=\frac{3^j}{2^{j+1}}D_j(v).                       \tag{2}
\]

Conversely this u gives a kept edge exactly when it is an odd integer.
Its numerator is 1 modulo 3, so it is automatically prime to 3. Its
positivity follows from v>0. Divisibility by 2^(j+1), with u odd,
also gives v_2(3^jv-1)=1; the resulting odd part plus one is
2^j u, so its quotient address is indeed (j,u).

The positive even integer D_j(v) has a finite binary valuation r.
Using 3^jv+1=D_j(v)+2^(j+1)v, the condition that u be odd is
equivalent to r>=j+2. Each kept edge reduces r by j+1. Consequently
the exact number of visited states is

\[
 \ell(j,v)=1+\left\lfloor\frac{v_2(D_j(v))-1}{j+1}\right\rfloor.
                                                               \tag{3}
\]

No rational zero of D_j is an allowed positive integer state. Since
D_j(v)<3^jv, (3) is less than 3+log_2 v. Together with (1), this
proves the stated uniform bound 4+3 log_2 v. None of these paths
repeats a state: the lowest layer decreases, while (2) increases v.

## Occupation and all source tails

Let p_y be the indicator vector of the finite K path from y, including
its last state before an omitted edge. Its norm is sqrt(ell(y)), so

\[
 \|p_{(j,v)}\|_2
 \le\sqrt{4+3\log_2 v}\le 2+\log_2 v.                    \tag{4}
\]

For any finite set of sources, Minkowski bounds their combined
occupation norm by the sum of their masses times (4). The full sum is
bounded by allowing all positive v, including nonunits, and using
sum_{j>=1}2^(-j)=1. In the band 2^k<=v<2^(k+1) it is at most
(k+3)2^(-k). Therefore

\[
 \sum_{j,v}a(j,v)\|p_{(j,v)}\|_2
 \le\sum_{k\ge0}(k+3)2^{-k}=8.                          \tag{5}
\]

Monotone convergence over finite source sets now gives Ga in ell2 and
the bound eight. Intersections of paths are included by Minkowski;
they have not been discarded or assumed independent.

For sources with j>J, the same calculation gives 8*2^(-J). For
v>=2^k it instead gives

\[
 \sum_{r\ge k}(r+3)2^{-r}=2^{1-k}(k+4).                 \tag{6}
\]

Adding these bounds, harmlessly counting their overlap twice, proves
the stated source-tail estimate. It is a bound on the omitted complete
K paths, including any of their states outside a finite panel.

The argument uses finite positive integers in (1) and (3). It is not a
density statement, nor an assertion that a negative or 2-adic center
has a finite valuation reserve. The estimate gives no control of the
occupation injected by later omitted edges.
