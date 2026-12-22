---
name: theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_proof
desc: |
  Use the barrier estimate at the critical slope on dyadic
  intervals. Shorten the deadline for upper bounds and retain
  the full deadline on one complete interval for the lower bound.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

***

For [[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_index|L14143]]
we use `prop_rate_barrier` in
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`.
All rate labels below refer to that file.

## The progression estimate and its range

Put $\theta=\log_2 3$, $d=28/87$, $a=(1-d)^{-1}=87/59$.
For fixed $c,C\ge0$ take $m\ge1$, $x_0\ge2^m$, $0\le K\le cm$
integral and $x=x_0+3^Ku$ on the integers $0\le u<2^m$.
For $1/2\le\alpha\le\lambda$ and integer $0\le N\le am+C$,
`prop_rate_barrier` gives
$$
 \log_2\#\{u:T^jx\ \square\ 2^{-(1-\theta\alpha)j}x
             \text{ for }1\le j\le N\}
    =m-(1-H_2(\alpha))N+o(m)
$$
for each $\square\in\{\ge,>\}$, uniformly in the remaining
data. In particular $\alpha=\lambda=1/\theta$
gives exactly the two barriers at the initial value.

For $m<N\le am$ the upper bound uses `prop_rate_upper` with
all $N$ letters random. The unique index modulo $2^N$ of
each word must belong to $[0,2^m)$ for the word to occur.
Thus the $\ell=N-m$ high bits must vanish, and $\ell\le dN$
is precisely $N\le am$.
The mass bound for that cell is $2^{-\ell+o(m)}$. On weak
survival the accumulated logarithmic correction is
$O(N2^{-m})$ since all previous states are at least $2^m$.
Thus the final odd count is at least $\lambda N-o(1)$.
At bias $\lambda$ every such word has weight at least
$2^{-NH_2(\lambda)-o(1)}$. Dividing the cell bound by this
weight gives $2^{m-\eta N+o(m)}$. For $N\le m$ each word
occurs $2^{m-N}$ times. For larger $N$ beyond $am$ the upper
bound can shorten the deadline by $O_C(1)$.

The lower bound of `prop_rate_barrier` counts words with at least
$\lambda j$ ones at every prefix of length $j$. These give
strict excess since $3^{J_j}>2^j$ at each positive time and
the affine offset is nonnegative. Here $J_j$ counts odd
departures before time $j$. For a
linear extension the proof uses `lem_rate_match` in base two
with $\ell\le28m/59+C$, split at $\lfloor\ell/2\rfloor$.
After an initial run of $\lceil\delta m\rceil$ ones with
$0<\delta<1/50$, the two margins in
`stopping_times_rates_weights` divided by $m$ are at least,
up to $O_C(1/m)$,
$$
 \frac37\frac{49}{50}-\frac{14}{59}=\frac{539}{2950},
 \qquad
 \frac37\left(\frac{49}{50}+\frac{14}{59}\right)
                 -\frac{28}{59}=\frac{139}{2950}.
$$
Both are positive, so allowing the extra $C$ steps keeps
both margins positive for large $m$. The initial surplus of
ones covers the prefix errors in the two matches. Sending
the matching loss and then $\delta$ to zero gives mass at
least $2^{-\ell-o(m)}$ on words of count $\lambda N+o(m)$.
Their individual weights are $2^{-NH_2(\lambda)+o(m)}$,
giving the required count. For $1\le N\le m$ and for
$0<N-m=o(m)$ the same proposition uses cyclic rotation.

## Checking the exponent

In `lem_hypercontractive_digits` the finite bound
`stopping_times_rates_certificate` is below $0.2023$.
With $L_0=3^8$ and $r=174/143$, the squared norm comparison
on $L_0$ standard deviations costs
$L_0^{2/r-2/(28/23)}=L_0^{1/1218}$. The product of
$0.2023$ with this factor is below $0.2039$, which is
below $(r-1)^{3\ln(2)/2}$. Hence the ternary exponent in
`lem_rate_replace` is $2/r-1=56/87=2d$. The other case in
`stopping_times_rates_budget` uses $\log_2(5/4)>d$, or
$5^{87}>2^{202}$. These give the same $d$ in both groups.

The integer calculation in `paper/checks/check_rates.py`
gives deficit $174347953838$ in units of $10^{-24}$.
The two sums of rounded upper bounds in the certificate are
$562406127741969$ for residues $1,2,5,7$ and $1534396745362618$
for $4,8$ modulo nine. The larger sum $S$ satisfies
$L_0^9(S/10^{24})^5<0.20225^{14}$. The error from restoring
the missing mass is below $10^{-6}$ after scaling. The same
calculation bounds the logarithms in $1-a\eta$ using
`stopping_times_rates_log`.

## Passing to all starts

Put $L=\lfloor v\rfloor$. Cover $[1,X]$ by the integer
intervals $[2^m,2^{m+1})$, $0\le m\le L$, allowing the last
one to overrun $X$. Each has $x_0=2^m$ and $K=c=0$.
For an upper bound shorten the deadline on that interval to
$N=\min(n,\lfloor am\rfloor)$ and apply the proposition with
$C=0$. The logarithm of either count is at most
$$
 m-\eta\min(n,am)+o(L)
$$
uniformly in $m,n$. Indeed the error on all sufficiently
large $m$ is at most any prescribed positive multiple of $m$
apart from rounding. The bounded intervals, including $m=0$,
cost $O(1)$ in this upper bound.

Since $1/2<\lambda<2/3$ we have
$H_2(\lambda)\ge H_2(2/3)>5/6$, hence $a\eta<1$.
The function $t-\eta\min(n,at)$ increases with $t$.
At $t=v$ it equals $v-\eta n$. Summing at most $L+1$
bounds adds only $\log_2(L+1)=o(v)$ to the logarithm.

For the lower bound use $m=L-1$ and $N=n$ on the complete
interval $[2^{L-1},2^L)$. Here $m=v+O(1)$ and
$n\le av<a(m+2)<am+3$. Thus $C=3$ suffices in the
proposition even for strict excess. This proves both formulas,
including the empty test at $n=0$.

Finally every start with $\tau(x)=\infty$ contributes to
the weak count at $n=\lfloor av\rfloor$. Its upper bound
is $2^{(1-a\eta)v+o(v)}=X^{1-a\eta+o(1)}$.
