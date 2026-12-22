---
name: theory/g2_divergence/L14060_oscillation_of_balanced_counts/_proof
desc: |
  Retain the first-visit correction at fixed date and odd count.
tags: []
sources: []
created: 2026-12-17T15:01:58Z
updated: 2026-12-17T15:01:58Z
---

# theory/g2_divergence/L14060_oscillation_of_balanced_counts/_proof

[[theory/g2_divergence/L14060_oscillation_of_balanced_counts/_index|..]]

***

The affine identity is $4^m y=3^m x+U$. Conversely, reverse the
specified bits. A zero doubles the site. At a one, reduction modulo
three gives the current site $z\equiv2\bmod3$, so $(2z-1)/3$ is a
positive odd parent. After removing this step and dividing out three,
the congruence for the remaining word holds. This recovers exactly
one start, and its parities recover the list.

Write
$$
 W_n(x)=\frac{2^n T^n x}{3^{J_n(x)}x}
       =\prod_{\substack{0\le i<n\\ T^i x\ {\rm odd}}}
          \left(1+\frac1{3T^i x}\right),\qquad B=\ln(29/20).
$$
Before a first visit to $y$ the departures are distinct. A departure
from one there is possible only for the path from one to two of
length one, since only two maps to one. Hence the first-visit log
product belongs to $[0,B]$ by L13889 and $4/3<29/20$. Every arrival
at a nonperiodic terminal is a first visit. Then
$x/(R_m y)=1/W_{2m}(x)>20/29>4/m$, proving the vanishing.

Fix a periodic $y$. The product on a lap gives $0<\Lambda<B$ by
L13889 on an extra cycle and directly on the ordinary cycle.
The minimum cycle site is odd, prime to three and minimizes its
own tilted orbit. Thus L13778 gives $p_C>0$.

### The mark on a first visit

For starts visiting $y$ let $\tau(x)$ be the first visit date,
allowing zero, and $e(x)=\ln W_{\tau(x)}(x)$. On uniform inputs
through $X$, place mass $1/X$ at this mark for each visitor. These
measures converge weakly to an atomless measure $\nu_y$ of mass $p_C$.
We give details adapting L13863, proof §§1 and 2.

Stop on first hitting $[1,M]$ for fixed $M\ge y$, at site $z$.
That site determines whether $x$ visits $y$. On visitors,
$$
                  0\le e(x)-e(z)\le C_0 M^{-\eta}               \tag{3}
$$
with absolute $C_0$ and some $0<\eta<1$. Indeed all earlier states
exceed $M$ and are distinct. In the shell $[2^a,2^{a+1})$ omit at
most the final $a$ states of the segment. At most $O(2^a e^{-a/50})$
sites have more than $3a/5$ odd departures in the next $a$ steps by
the parity bijection and the binomial tail bound. The others have
distinct images bounded by $2\cdot3^{3a/5}+(3/2)^a$ by the affine
formula. Divide by $2^a$ and sum over shells meeting $(M,\infty)$,
using $3^{3/5}<2$. This bounds the omitted log product as in L13807,
proof §1.

By L13807 (1) the first site in any fixed target set with shell counts
$m_a$ satisfying $\sum_a\sqrt{(1+a)m_a/2^a}<\infty$ has a limiting
law in total variation, including a separate label for no visit.
For $[1,M]$ denote the masses by $d_{M,z}$. Thus the truncated mark
has limit $\sum_{z\le M,\ z\to y}d_{M,z}\delta_{e(z)}$, where $z\to y$
means eventual visit. The total mass is $p_C$. By (3) all subsequential
limits of the original measures on $[0,B]$ agree on Lipschitz tests
as $M$ grows, giving $\nu_y$ and the same limit for the truncated laws.

To rule out an atom at $u$, form one set $A$ of visitors $w$ in each
shell $[2^a,2^{a+1})$ satisfying
$$
        \tau(w)\le129(a+1),\qquad
        |e(w)-u|\le(1+C_0)2^{-\eta a}.
$$
At any fixed pair of date and odd count the mark equals a constant
minus $\ln w$. Thus $m_a\ll(a+1)^2(1+2^{(1-\eta)a})$ and the same
first-site law applies to $A$.

Let $v$ be the site of the first global minimum of $2^{i/128}T^i x$.
Restrict to $v\le D_0$. On visitors, $v$ belongs to the same basin,
so $\tau(v)$ is bounded in terms of $D_0,y$. For large $a$ with
$2^a>\max(D_0,y)$ start at $x\ge2^{a+1}$. The first site
$w<2^{a+1}$ is at least $2^a$ and occurs no later than the tilted
minimum. The tilt bounds the time from $w$ to $v$ by $128(a+1)$.
Continuing to $y$ bounds $\tau(w)$ by $129(a+1)$ for all sufficiently
large $a$, even if a first visit preceded $v$. By (3),
$|e(x)-u|<2^{-\eta a}$ forces $w\in A$. Hence the first site in
$A$ is at least $2^a$. For fixed $a,D_0$ take $X\to\infty$.
The open interval bound for weak convergence gives
$$
 \nu_y(\{u\})\le \pi((D_0,\infty))+
                \sum_{w\in A,\ w\ge2^a}d_{A,w},
$$
where $\pi$ is the limiting tilted minimum law of L13778 and
$d_{A,w}$ the first-site masses. The finitely many small starts
have vanished. Send $a$ and then $D_0$ to infinity.

### Retaining both counters

For integers $0\le l\le C_1\ln m$ with any fixed $C_1$, set
$n=2m-lP$, $j=m-lK$. Let $\mu_{m,l}$ give mass $\sqrt m/x$
at $e(x)$ when $\tau(x)=n$ and $J_n(x)=j$. Uniformly in this range,
$$
      \sup_{I\ {\rm interval}}|\mu_{m,l}(I)-\mu_y(I)|=o(1),
      \qquad \mu_y=\frac c{\sqrt\pi}\nu_y.                     \tag{4}
$$
In fact use the first site $z$ in $[1,M]$ with $M$ fixed as before.
For each $z\to y$ the required first-hit counters at $z$ are
$h=n-\tau(z)$ and $i=j-J_{\tau(z)}(z)$. Write $F_z(h,i)$ for
the reciprocal sum on this first hit of the set. Put
$\theta=\log_2 3$, $\gamma=1-\theta/2$ and $b=\log_2 z+h-\theta i$.
L13807 (2), with $\phi$ the standard normal density, gives
$$
 \sqrt{b/\gamma}\,F_z(h,i)=
 2c d_{M,z}\phi\!\left(\frac{2i-h-2\log_2 z/\theta}
                              {\sqrt{b/\gamma}}\right)+o(1).
$$
Here $b=2\gamma m-l\Lambda/\ln2+O_{M,y}(1)$ and the argument is
$O_{M,y,C_1}((1+\ln m)/\sqrt m)$. Thus
$\sqrt m F_z(h,i)\to c d_{M,z}/\sqrt\pi$ uniformly in $l$.
Summing the finite list gives bounded total mass and the claimed
limit for the truncated marks. Use (3) on Lipschitz tests and send
$M$ to infinity after $m$. Atomlessness lets us choose a finite grid
of arbitrarily small limiting masses between successive points.
Approximating half-lines at its points by Lipschitz tests and using
monotonicity proves (4), including either convention for endpoint ties.

### Lap phase

Let $v_0$ be the least odd cycle site. Let $Q$ be the closure of the
reciprocals of first-visit products to $v_0$ from odd starts in this
basin. L13826 (2) makes $Q$ compact, null and bounded away from zero.
Initial halvings do not change a product. Following the start to
$v_0$ and then to $y$ gives a visit that differs from the first
by whole laps. Thus $e(x)\bmod\Lambda$ lies in
$$
                 S=(e(v_0)-\ln Q)\bmod\Lambda.
$$
This includes first visits during initial halvings. The logarithm
is Lipschitz on $Q$ and only finitely many translates of its bounded
image meet one fundamental interval. Therefore $S$ is compact and
null on the circle. By closedness it supports the projection of $\mu_y$.

Set $a=\ln m$, $H=\ln4$. An arrival counted at date $2m$ adds $l$
whole laps to the first visit. Then $x/(R_m y)=\exp(-e(x)-l\Lambda)$.
The band requires $0\le a-e(x)-l\Lambda\le H$, and the factor
converting $\sqrt m/x$ to the normalized count is
$\exp(a-e(x)-l\Lambda)$. Only $O_y(1)$ integers $l$ are relevant,
all nonnegative and $O_y(\ln m)$ since $B+H<\ln8$. For large $m$
all these lap counts fit both counters. The weights on this band
have bounded variation uniformly in the translate, so (4) yields
$$
 B_m(y)=f_y(\ln m)+o(1),\qquad
 f_y(s)=\int\sum_{l\in\mathbb Z}
 e^{s-e-l\Lambda}{\bf1}_{[0,H]}(s-e-l\Lambda)\,d\mu_y(e).
$$
For each start above one that reaches one, the first visit to two
is one step earlier. The last step is even and contributes no mark.
The sole exception at the start one has zero limiting mass. Thus
$\nu_1=\nu_2$, giving the same ordinary profile.

The profile is periodic and continuous by atomlessness and bounded
convergence. It is strictly positive since $H>\Lambda$ and $\mu_y$
has positive mass. Integrating over one period gives
$(e^H-1)cp_C/\sqrt\pi$, proving the mean in the statement.
Outside $S\cup(S+H)$ the indicators are locally constant on the
whole support. On any lifted open gap $f_y(s)$ is therefore a
positive constant times $e^s$. Such gaps exist, proving nonconstancy.

Finally $\ln2/\Lambda=1/(P-K\log_2 3)$ is irrational. If the continuous
difference $f_y(s+\ln2)-f_y(s)$ vanished identically, density of the
rotation would force constancy. Its integral is zero, so it takes both
signs with positive margins on open arcs. The backward translates
of each arc by nonnegative multiples of $\ln2$ cover the circle.
A finite subcover gives bounded gaps in $k$ for each sign. The errors
at both powers tend to zero, proving (2) with smaller margins.

The largest odd site $w$ on an extra cycle has even successor, hence
$w\equiv1\bmod4$. From the previous odd site $u$ one has
$2^h w=3u+1<4w$ with $h\ge1$. Thus $h=1$ and $w\equiv2\bmod3$,
giving $w\equiv5\bmod12$. This proves the fixed-site criterion.

## Comparison and inputs

* *Balanced parity counts in the Collatz problem* gives the unmarked
  first-visit estimate in Lemma 4.1 and the lap identity
  $\ln(R_m/x)=l\Lambda-\ln y+e(x)$ in the proof of Theorem 1.1
  (§4, equation labeled `eq:lap-location`).
  Its harmonic sum uses logarithmic width $u\sqrt{\pi m}$. At a
  fixed site, ignoring boundedly many boundary laps costs
  $O_{C,u}(m^{-1/2})$ there. Here the width is $\ln4$ and those
  laps can supply the entire count. Equation (4) retains the mark.
* L13784 gives the unmarked normalization at one. L14021, proof
  §2, keeps the mark for strict arrivals. Here both the total
  duration and the odd count are fixed on a first visit.
* L13838 fixes $i_1=0$, an odd terminal above one and one lower
  cutoff on $U$. Its maximum test does not give this two-sided
  interval profile at one. L14052 uses differences of weighted
  harmonic sums. L14053 treats first crossings of a moving level.
  Neither fixes the balanced odd count.
* The proof uses L13778 for tilted minima and positive basin mass,
  L13807 for first-site laws and the joint local limit, L13826 for
  closed null support, and L13889 for the distinct product. L13863
  gives the model for truncating marks and excluding atoms at one.
