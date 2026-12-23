---
name: theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/meeting_dates
title: "Predicting the first simultaneous meeting date"
desc: |
  For starts such as n and 5n, bound the chance of guessing
  the first simultaneous meeting date given the meeting site
  and all differences of odd counts.
tags: []
sources: []
created: 2026-12-22T21:05:37Z
updated: 2026-12-22T21:06:46Z
---

# Predicting the first simultaneous meeting date

[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|..]]

***

Take $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers and let
$J_t(x)$ count the odd sites $T^i x$ for $0\le i<t$. Fix positive
integers $\mathbf a=(a_1,\ldots,a_m)$ with some
$a_i/a_j\notin 3^{\mathbb Z}$, for example $(1,5)$. Draw $n$ uniformly
from $1\le n\le X$ or with weights proportional to $1/n$ on $(X,3X]$.

At each date $t\ge0$ put
$$
 D_t(n)=\bigl(J_t(a_i n)-J_t(a_1 n)\bigr)_{i=2}^m.
$$
Let $\tau$ be the first date when all $T^t(a_i n)$ agree, with
$\tau=\infty$ if they never do. On a finite meeting record
$Z=(T^\tau(a_1 n),D_\tau(n))$. For either law, as $X\to\infty$,
$$
 \sum_z\max_{t\ge0}\Pr(\tau=t,Z=z)
 \ll_{\mathbf a}(\log_2 X)^{-1/2}.                              \tag{1}
$$
Thus choosing up to $k$ finite dates for each $Z$ succeeds with
probability $O_{\mathbf a}(k/\sqrt{\log_2 X})$. The site determines
the whole common future. The bound averages over all inputs, counting
a miss as failure. It gives neither a bound conditional on a particular
site nor a lower bound on the chance of meeting.

## Comparing adjacent dates

Put $r=\lfloor(\log_2 X)/2\rfloor$. For any $t$ write
$$
 W_t(n)=\bigl((T^t(a_i n))_{i=1}^m,D_t(n)\bigr),\qquad
 H_t(b,c)=\sum_{bX<n\le cX}\frac{\delta_{W_t(n)}}n .
$$
We use only the upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at tier 0. For fixed integers $d\ge0$ and $I$, the pairs
$(T^s x,J_s(x))$ and $(T^s y,J_s(y)+d)$ agree except at
$O_{d,I}(2^s/\sqrt s)$ inputs in any block of $2^s$ consecutive
integers $x>0$ with $y=3^d x+I>0$, for every integer $s\ge1$.
The case $d=I=0$ is exact.

In $\ell^1$ we claim
$$
 \begin{aligned}
 H_{r+1}(2,6)&=H_r(1,3)+O_{\mathbf a}(r^{-1/2}),\\
 H_{r+1}(3,6)&=H_{r+1}(1,2)+O_{\mathbf a}(r^{-1/2}).
 \end{aligned}                                                  \tag{2}
$$
For the first line write $n=2u+j$, $0\le j<2$. At $s=r+1$ compare
$2a_i u$ with $2a_i u+a_i j$. The first starts with a halving,
giving the site and count from $a_i u$ at date $r$. For the second
line write $n=3u+j$, $0\le j<3$. Compare $a_i u$ with $3a_i u+a_i j$
at the same $s$. On agreement the second count is one less than
the first. This shift cancels in every difference in $D_s$.

In each comparison the first input ranges over a progression in a
positive interval of length $O_{\mathbf a}(X)$. Count failures on
the whole interval in blocks of $2^s$, charging the remainder in
full. Summing over $i,j$ costs $O_{\mathbf a}(X/\sqrt r+2^s)$ inputs,
each of weight $O(1/X)$. For $q=2,3$ use full groups $qu+j$ for
$X<u\le6X/q$, $0\le j<q$. This changes at most $q-1$ terms at each
end of $(qX,6X]$. Replacing $1/(qu+j)$ by $1/(qu)$ costs $O(X^{-2})$
per term and leaves weight $1/u$ per group. Since $2^s\le2\sqrt X$,
this proves (2).

Subtract the two lines. The left side becomes $H_{r+1}(2,3)$,
so $\|H_{r+1}(1,3)-H_r(1,3)\|_1\ll_{\mathbf a}r^{-1/2}$.
Each measure has mass $\ln 3+O(1/X)$.

## Recovering the first date

For $n>X$ there is no meeting through $r+1$ for large $X$. Indeed
$2^t T^t x=3^{J_t(x)}x+B_t(x)$ with $0\le B_t(x)\le3^t-2^t$,
since the offset starts at zero and stays fixed or becomes
$3B_t(x)+2^t$. When $a_i/a_j\notin 3^{\mathbb Z}$, the coefficients
$a_i3^{J_t(a_i n)}$ and $a_j3^{J_t(a_j n)}$ of $n$ are distinct
integers. A meeting would force $n\le3^t-2^t$, whereas
$3^{r+1}<4^r\le X$ for $r\ge4$.

From $W_t$ follow the sites until they agree, updating each count
difference by the corresponding difference of parities. Return the
remaining time and $Z$, or a single symbol if there is no meeting.
For $t=r,r+1$ this same map returns $\tau-r$ and $\tau-r-1$,
respectively, with identical $Z$ on finite meetings. For the
harmonic law put $b_{t,z}=\Pr(\tau=t,Z=z)$, zero for $t<0$.
Apply the map to the normalized measures $H_r(1,3)$ and $H_{r+1}(1,3)$.
It contracts total variation, and the miss masses agree. For each
$z$ the sequence in $t$ has finite support, so the sum of its positive
drops bounds its maximum and equals half its total variation. Thus
$$
 \sum_z\max_t b_{t,z}
 \le\frac12\sum_z\sum_{t\in\mathbb Z}|b_{t,z}-b_{t+1,z}|
 \ll_{\mathbf a} r^{-1/2}.
$$

For the uniform law take blocks $(B,3B]$ with $B=X/3^j\ge\sqrt X$
for integers $j\ge1$. On each block the uniform weights are at most
three times the normalized harmonic weights and $\log B\ge(\log X)/2$.
The sum of maxima for a mixture is at most the mixture of the sums.
The remaining inputs have mass $O(X^{-1/2})$, proving (1).

The ratio hypothesis is necessary. Otherwise write $a_i=a3^{d_i}$
with $a=\min_i a_i$ and $d_i\ge0$ integral. At any fixed date $s\ge1$
compare $an$ with each $a_i n$ as above. The same block count gives
$\Pr(\tau>s)\ll_{\mathbf a}s^{-1/2}+2^s/X$ for either law.
Fix $s$ large enough that at least half the mass meets by $s$ for
all large $X$. One date then has mass at least $1/(2(s+1))$.
