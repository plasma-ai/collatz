---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/weighted
title: "A weighted comparison for the visit clock"
desc: |
  Weighting the head collision by the count displacement bounds
  the loss in the terminal test for horizons from 960000.
tags: []
sources: []
created: 2026-12-22T16:10:05Z
updated: 2026-12-22T20:57:32Z
---

# A weighted comparison for the visit clock

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

We keep the [active notation](deadline.md) and the [calendar](early.md).
The new comparison uses the actual change in a threshold test under
each extra wait. In Fourier space this requires a first absolute
moment of the primitive transform. We also weight the head collision
estimate by a polynomial in the displacement of the head count.

## The test on dates 87 through 144

Write $Y_j$ for the [power ledger][power] entry divided by $10^{12}$.
By the [scalar induction](early.md),
$$
  z=M_{144}/Y_{144}\ge1,\qquad M_j\le zY_j\quad(84\le j\le144).
$$
Here $M_j$ includes bookings. Also $B_j\le M_{j-3}$ for raw active mass,
and $Y_{144}=.031839273599$.

Fix $960000\le K\le400000000$ and $U(s)=1_{\{s<2K-13000\}}$.
Let $W_q$ average over the time $T_q$ for $q$ marks from fair bits.
For $87\le j\le144$ define
$$
 L_j=A_j(m,W_{K-d_{j+3}}U), \qquad
 m=d_{j+3}-d_j,\quad n=d_{j+4}-d_j.
$$
As in [the active comparison][active], $L_j$ counts the active
contribution, excluding bookings. It takes the parent histogram
at time $S$ and precision $m$, pairs it with the suffix density
marked by the displayed test, and sums over $S\in I_j$. The suffix
density is the density of the address modulo $3^m$ for $m$ further
marks, with each outcome weighted by the test at time $S+T_m$.

When $87\le j<144$, $L_{j+1}$ is bounded above by the same expression
at date $j$ with precision $n$ and test $W_{K-d_{j+4}}U$. Indeed this
counts all continuations through the next date without a further
window or weight reduction. Projecting this new suffix density to
$m$ trits gives exactly the old pairing by the convolution identity.
We bound the increase in $L_j$ by estimating the detail between
these precisions.

## A moment of the primitive transform

At depth $r$ and a primitive frequency let $\nu_v$ denote the
expectation of the Fourier character of the address times
$1_{\{T_r=v\}}$. In particular $|\nu_v|\le\Pr(T_r=v)$.
For $1158\le r\le100000$ we use
$$
 \left|\sum_v\nu_v\right|\le\sqrt{2.5/r^5},\qquad
 \sum_v|\nu_v|\le 295/r^{5/2},\qquad
 \sum_v |v-2r|\,|\nu_v|\le C/r^2,                 \tag{1}
$$
where $C=3000$ through $r=20000$ and $3400$ above that.
The first bound is [primitive_of_mixed][scalar]. For the second
apply [bound_1158][marked] to a complex mark rotating each
$\nu_v$ to the nonnegative axis. Its constant satisfies
$.00000646\cdot1158^{5/2}<295$.

For the third take $a=\lceil b\sqrt{2r}+b^2\rceil$.
The binomial tail on $2r+x$ or $2r-x$ bits gives
$\Pr(|T_r-2r|>x)\le2\exp(-x^2/(4r+2x))$ for positive integer $x$.
The lower event is empty when $2r-x\le0$. For $x\ge a$ the exponent
in absolute value is at least $x a/(4r+2a)$, which at $x=a$ is at
least $b^2/2$. The absolute moment is thus bounded by
$$
 a\,295/r^{5/2}
       +2e^{-b^2/2}(3+2\sqrt{2r}/b).
$$
Indeed the tail sum from $a$ is at most the first bound plus its
integral from $a$ to infinity. After multiplying by $r^2$ bound
the first term by $295(b\sqrt2+(b^2+1)/\sqrt{r_{\min}})$ and the
second at $r_{\max}$. The checker uses $b=5.3,5.8,6.2,6.5,6.8$
on the successive ranges with endpoints
$1158,3000,7000,20000,50000,100000$.

We use the $\ell^2$ norm in **time**, in addition to the Fourier
estimate on addresses. For $G=W_Q U$ on integer times, the first
difference of $G$ is, up to reflection, shift and sign, the mass
function of $T_Q$. Hence, for $Q\ge16000$,
$$
 \|\Delta G\|_2^2
 =\frac1{2\pi}\int_{-\pi}^{\pi}(1+4(1-\cos x))^{-Q}\,dx
 \le .204/\sqrt Q .                                \tag{2}
$$
This uses Parseval and the geometric waiting time transform
$e^{ix}/(2-e^{ix})$. On $|x|\le.1$ the denominator before taking
powers is at least $e^{1.95x^2}$ by the fourth-degree cosine bound
and $e^u\le1/(1-u)$. Outside, it exceeds $e^{1/60}$. Thus the
integral with its factor is at most
$1/(2\sqrt{1.95\pi Q})+e^{-Q/60}$.

## Weighted head collision

Split $(m,n]$ at $m+\lfloor i(n-m)/10\rfloor$ for $0\le i\le10$.
On a band $(l,u]$ let
$$
 h=\lceil317u/200\rceil,\qquad
 w=\lfloor\sqrt{7\cdot35h/20}\rfloor+1,\qquad
 J=[\lceil h/2\rceil-w,\lfloor h/2\rfloor+w]\cap\mathbb Z .
$$
Retain the [good heads][clip] with mark count $d\in J$ and all
prefix multipliers below $2^{34}$. For $R_d$ the corresponding
head density at $u$ trits, put
$$
 \omega_d=\left(1+\frac{(2d-h-48)^2}{8h}\right)^2.
$$
With normalized residue norms we claim
$$
                 \sum_{d\in J}\omega_d\|R_d\|_2^2\le122.       \tag{3}
$$

By [headDensity_square][collision], since $3^u\le2^h$, the left side
is at most the fair expectation on retained heads of
$\omega_d(1+2\operatorname{boff})$. The term $1$ can be estimated
over all heads. Twice the offset is the sum over marked positions
$i+1$ of the preceding multiplier $3^k/2^i$ with $k$ prefix marks.
Multiplying the fair probability by this multiplier makes those
$i$ prefix bits independent with mark probability $3/4$. The mark
at $i+1$ costs $1/2$ and later bits stay fair.

Keep only the prefix barrier on the first $i$ bits for
$i<1100$. In this tilted experiment let $p_{i,k}$ be the probability
of surviving through $i$ with $k$ marks. For $a=0,1,2$ form
$$
 m_{2a}=48^{2a}+\tfrac12\sum_{i<1100,k}p_{i,k}(2k-i+1-48)^{2a}.
$$
In each summand the remaining fair signs contributing to
$2d-h-48$ have zero odd moments, second moment at most $h$
and fourth moment at most $3h^2$. The same applies for the
standalone term $1$ with initial shift $-48$. Expanding the
polynomial gives the bound
$$
 m_0+\frac{m_0+m_2/h}{4}
     +\frac{3m_0+6m_2/h+m_4/h^2}{64}.
$$
For $i\ge1100$ use the survival probability through 1100 and
$\omega_d\le80$ on retained counts, adding at most
$80h\sum_k p_{1100,k}/2$. The checker uses $13000\le h\le300000$
and evolves $4^i p_{i,k}$ by adding one copy for a skip and three
for a mark, deleting cells with $3^k\ge2^{i+34}$. The resulting
upper bound is less than $121.001$.

## The comparison price

For a frequency of conductor $p\in(l,u]$ use the
[head decomposition][head]. The retained transform has the form
$\sum_{d\in J} V_d t_d(S)$ where $V_d$ is the Fourier coefficient
of $R_d$ at that frequency. Up to the unit frequency change from
the common head length, the continuation is
$$
 t_d(S)=\sum_v \nu_v G(S+h+v),\quad
 r=p-d,\quad G=W_Q U,\quad Q=K-d_j-p .
$$
Indeed the last $n-p$ waits beyond the conductor enter only through
their duration, adding to the previous smoothing by $K-d_{j+4}$
waits. Here $Q\ge K-d_{j+4}\ge16000$.

Set $N_j=|I_j|$ and $g_j^2=.204/\sqrt{K-d_{j+4}}$.
Subtracting $G(S+h+2r)$ inside the sum and using (1)–(2) gives
$$
 \|t_d\|_{\ell^2(I_j)}
 \le \sqrt{N_j}\sqrt{2.5/r^5}+g_j C/r^2.
$$
The translated difference has norm at most
$|v-2r|\|\Delta G\|_2$ by telescoping on all integer times.
Let $b_d$ be the resulting bound using $r=l+1-d$ and the larger
constant $3400$ if $u-d>20000$.

For each frequency, weighted Cauchy–Schwarz and the time sum give
$$
 \sum_{S\in I_j}\left|\sum_d V_d t_d(S)\right|^2
 \le\left(\sum_d\omega_d|V_d|^2\right)
           \left(\sum_d b_d^2/\omega_d\right).
$$
Now sum over the frequencies of the band. Parseval and (3) bound
the sum of the first factors by 122. This is the
[head energy argument][sum] with the time sum taken before the
worst bound over the frequencies. Sum over the ten disjoint bands
to get $E_j=\sum_{\rm bands}122\sum_{d\in J}b_d^2/\omega_d$ as
an upper bound on the total retained energy over all parent times.

By [the same discarded-head estimate](deadline.md)
and Cauchy–Schwarz with the histogram cap $.376$,
$$
 L_{j+1}-L_j\le z e_j(K),\qquad
 e_j(K)=\sqrt{.376Y_{j-3} E_j}+.376 N_j\cdot10\cdot2^{-33}.
$$
This uses $\sqrt z\le z$ and $B_j\le zY_{j-3}$. For the finite sum
the checker groups up to 16 consecutive $d$ together, using the
smallest residual depth, largest $C$ and lower bound on $\omega_d$
from the distance to the center of its quadratic. The three
coefficients in the square are accumulated separately.

## Initial probability and terminal mass

At date 87 the parent lower displacement is $-10948$.
The active weight reaching $d_{90}=81423$ before $2d_{90}-11800$
is at most
$$
 \epsilon=.376(1+2m/852)/50000000,\qquad m=d_{90}-d_{87}=8947 .
$$
This follows by the [early binomial tail sum](deadline.md)
since $852^2\ge72m$. From any later time the probability under
the remaining fair waits to avoid $U$ is at least
$$
 p(K)=\tfrac12+\frac{b-1}{2\sqrt N}
                   \left(1-\frac{b^2}{3N}\right),\qquad
 b=600,\quad N=K-d_{90}-b.
$$
Indeed fewer than $N+b$ marks in the next $2N$ bits suffice.
For $p_i=\Pr(\operatorname{Bin}(2N,1/2)=N+i)$,
$p_0\ge1/(2\sqrt N)$ by induction and
$p_i/p_0\ge1-i^2/N$ by multiplying the adjacent ratios.
Add $p_1,\ldots,p_{b-1}$ to the lower half including the center,
and use $\sum_{i=1}^{b-1}i^2\le(b-1)b^2/3$.
Thus $L_{87}\le z(1-p(K))Y_{87}+\epsilon$.

At date 144 the high end $2d_{147}+70854$ costs at most
$\eta=.376 N_{144}/10^{12}$ as in [the earlier calculation](deadline.md).
Below this end the remaining fair waits to $K$ exceed their
mean by more than $99000$ with probability at most $.01$,
by [upper_wait][law]. Hence for the terminal test
$1_{[2K-13000,2K+170000]}$, smoothed back to $d_{147}$,
the date-144 mass including bookings is at least
$.99 M_{144}-L_{144}-\eta$.

For a terminal date require also $K\le d_{256}$. Indeed
$d_{147}=943393<960000$, so in this range there is a date
$144\le j<253$ with $d_{j+3}\le K\le d_{j+4}$. The estimates
through date 144 use the full numerical range up to $400000000$.
From date 144 to this $j$ use the [all-times comparison](deadline.md)
with its cost $c_*<.001374$ and its normalization
$M_{144}/.031=zY_{144}/.031$. The net marked mass divided by $z$
is at least
$$
 .99Y_{144}-(1-p(K))Y_{87}-\epsilon-\eta
      -\sum_{j=87}^{143} e_j(K)-c_*Y_{144}/.031 > .004416.
$$
The checker uses nine intervals of $K$, evaluating the decreasing
price at the lower endpoint and the decreasing gain at the upper
endpoint. The gain is decreasing since $N\ge b^2$.
This covers both the mid threshold $.0035$ and the late threshold
$.004$, including $K=d_{249}$.

## Clock levels

Use [the same visit argument](deadline.md)
with $X=13000$. For $390000\le L<149999998$ the mid choice
$K=\lceil(L+13001)/\gamma\rceil$ lies between $960000$ and
$d_{256}$. The smaller lower level is sufficient for the
[seed stopping test][stop] since $4223<L-68$, and for
[padding][pad] since $100<L-68$. These and the horizon check
are the uses of the lower level in the mid proof. The late choice
$H=\lceil(L+13118)/\gamma\rceil$ works as before.

[power]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPower.lean
[active]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ActiveClock.lean
[scalar]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastPowerGrid.lean
[marked]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/PrefixCrestFinal.lean
[clip]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HeadClip.lean
[collision]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HeadCollisionPack.lean
[head]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/ErrorClock.lean
[sum]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Five/HeadBoundSum.lean
[law]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Forecast/ForecastClockLaw.lean
[stop]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidBook.lean
[pad]: https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Comparison/MidPad.lean
