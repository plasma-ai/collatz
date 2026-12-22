---
name: theory/g2_divergence/L14025_midpoint_and_crossing_rates
desc: |
  Rates for the largest weight at a middle minimum control
  the time to reach one. Visits give the crossing law on
  escape and a lower mass bound at every support point.
tags: []
sources: []
id: L14025
statement: |
  Use positive shortcut T, odd return S and first entry time
  tau to {1,2}. Let M_N be the largest sum of 1/x for a common
  minimum y>1 of x,...,T^(2N)x first attained at N. Put d=31/6.
  For a,b>0, M_N=O(N^(-b)) implies tau(x)=O(x^min(1+1/b,d/b)),
  while tau(x)=O(x^a) implies M_N=O(N^(-23/(500a))). For 0<g<=1,
  M_N=O(exp(-h N^g)) for some h>0 implies
  tau(x)=O((1+ln x)^(1+d/g)). Conversely for a>=1,
  tau(x)=O((1+ln x)^a) implies M_N=O(exp(-h N^(1/a)))
  for some h>0.
  Put c=ln(4/3)/2 and let b_* be the infimum of the
  odd strict arrival constants of L13814(1) at odd targets
  prime to three. For each escaping component E let eta_E
  be its measure in L14021 proof (5). Its support K_E is
  the closure of the limiting products H(v) for odd v in E
  prime to three. For t in K_E and 0<r<=diam(K_E),
  eta_E([t-r,t+r]) >= c b_* r/400. Thus if k>=1 distinct
  components escape then c-W(1-r) >= k c b_* r/400 for all
  sufficiently small r>0, with W as in L14021. In fact
  liminf as r decreases to zero of (c-W(1-r))/r is at least
  4k c b_*/(1+B), where B is the sum over i>=1 of
  3^(i-1) 2^(-1-floor(128 i log2(3)/127)).
  For 0<t<1, eta_E([0,t))/c is the sum of the densities of
  visits to odd v in E prime to three with H(v)<t<=H(Sv).
  On any open interval in (0,1) of length l missing K_E the
  same finite list works throughout, with 3v+1<=1/l.
  [map: shortcut T and odd returns S]
status: proved
tier: 0
depends_on: [L13505, L13814, L13904, L14003, L14006, L14020, L14021]
created: 2026-12-16T22:22:34Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14025_midpoint_and_crossing_rates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14025_midpoint_and_crossing_rates/_proof|_proof]]: Charge each drop to one logarithmic sum. Count visits
and incoming branches at a common tilted minimum date.

***

**A long wait for a lower record forces a large weight at the
middle date. On escape, visits to individual integers determine
the crossing measure, even at its flat intervals.**

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$.
Write $\tau(x)$ for first entry to $\{1,2\}$, allowing time zero.

## The middle date

In the notation of
[[theory/g2_divergence/L14020_middle_minimum/_index|L14020, the first minimum through a finite horizon]],
let $A_N(y)$ sum $1/x$ over starts whose minimum through date
$2N$ is first attained at date $N$ with value $y$. Put
$M_N=\max_{y>1} A_N(y)$ and $d=31/6$. For $a,b>0$,
$$
 \begin{aligned}
  M_N\ll N^{-b}&\quad\Longrightarrow\quad
     \tau(x)\ll x^{\min(1+1/b,d/b)},\\
  \tau(x)\ll x^a&\quad\Longrightarrow\quad
     M_N\ll N^{-23/(500a)}.
 \end{aligned}
$$
For $0<g\le1$ and $a\ge1$,
$$
 \begin{aligned}
  M_N\ll\exp(-hN^g)&\quad\Longrightarrow\quad
      \tau(x)\ll(1+\ln x)^{1+d/g},\\
  \tau(x)\ll(1+\ln x)^a&\quad\Longrightarrow\quad
      M_N\ll\exp(-h'N^{1/a})
 \end{aligned}
$$
with $h>0$ in the hypothesis and some $h'>0$ in the conclusion.
Thus the existence of some stretched exponential rate is
equivalent to a polynomial bound in the input bit length.
Neither rate is established here.

## The crossing measure

Put $c=\ln(4/3)/2$. Write $H(x)$ for the product of $3v/(3v+1)$
over all odd departures $v$ from $x$, including repetitions.
Use the first crossing limit $W$ and its component measures
from [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, (5)]].
For $0<t<1$,
$$
                c-W(t)=\sum_E\eta_E([t,1]),
$$
over escaping components $E$. Two starts are in the same
component if their trajectories meet, allowing different dates.

Let $S$ be the odd return and $U_E$ the odd sites of $E$ prime
to three. Let $\lambda_v$ be the natural density among all
positive integers of starts ever visiting $v$. Then
$$
 K_E=\operatorname{supp}\eta_E=\overline{\{H(v):v\in U_E\}},
 \qquad
 \frac{\eta_E([0,t))}{c}
    =\sum_{\substack{v\in U_E\\H(v)<t\le H(Sv)}}\lambda_v.
$$
On any open interval in $(0,1)$ of length $l$ missing $K_E$,
the same finite list gives the sum throughout, with $3v+1\le1/l$.

Let $b_*>0$ be the infimum over all positive odd targets prime to
three of the odd strict arrival constants in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814, (1)]].
For $t\in K_E$ and $0<r\le\operatorname{diam}K_E$,
$$
           \eta_E([t-r,t+r])\ge c b_* r/400 .
$$
In particular $1\in K_E$. If at least $k$ distinct components
escape, then $c-W(1-r)\ge k c b_*r/400$ for all sufficiently
small $r>0$. The cutoff may depend on the $k$ components.
More precisely, with $B=\sum_{i\ge1}3^{i-1}2^{-1-\lfloor128i\log_2(3)/127\rfloor}$,
$$
       \liminf_{r\downarrow0}\frac{c-W(1-r)}r
                        \ge\frac{4kcb_*}{1+B}.
$$
A lower limit of $(c-W(1-r))/r$ below $4cb_* /(1+B)$ as
$r\downarrow0$ would exclude escape. This last test allows
additional cycles.

## Roadmap

An upper bound below the stated small-level threshold would
exclude escape. It would still allow additional cycles.
