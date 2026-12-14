---
name: theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series
desc: |
  Test whether the floor of a random real series is
  odd and agrees with its 3-adic value modulo 3^q.
  The scaled probability tends to the mass of escape.
  Restricting the fractional part to a short interval
  gives the mass of all starts missing one. Both
  masses use the real density sampled at odd integers.
tags: []
sources: []
id: L13865
statement: |
  For independent gaps with Pr(g_i=k)=2^(-k), k>=1,
  put H_i=sum_(1<=j<=i) g_j. Write Y,Z for the real and
  3-adic values of sum_(i>=1) 3^(i-1)2^(-H_i), f for
  the left-continuous density of Y, and Y' for the
  real series restarted after gap q. For integer q>=1
  and real d>=1+theta q, theta=log_2 3, let
  w=2^(1-d)3^q, y=floor(Y), A={y odd, y=Z mod 3^q,
  Y-y<w}. Then B(q,d)=2^d Pr(A) equals 2^d times
  the probability that (e-Y)/(2*3^q) mod 1 lies in
  (1/2-2^(-d),1/2), for any even e=Z mod 3^q.
  It equals 2 sum_x integral_0^1 f(x+2^(G_q(x)+1-d)u) du,
  over positive odd x, with Sx=(3x+1)/2^(g(x)),
  g(x)=v_2(3x+1), G_q(x)=sum_(0<=i<q) g(S^i x).
  Let pi(x)=2f(x), M the odd starts missing one and E
  those escaping to infinity. As q tends to infinity
  the law of ((Y-y)/w,Y') restricted to A and
  multiplied by 2^d converges weakly to uniform
  measure on [0,1] times pi restricted to M if
  d-q log_2(22/7) and 2q-d both tend to infinity,
  and to the same product with E if d>=1+theta q and
  d=1+theta q+o(q). In the latter case for each fixed
  R the scaled mass with Y<=R tends to zero.
  Thus B(2n,n log_2 12) tends to pi(M)
  and 2*3^q Pr(y odd, y=Z mod 3^q) tends to pi(E).
  Zero lower limit is equivalent respectively to
  all positive integers reaching one and to no escape.
  For theta<a<2 and l tending to infinity with l=o(q),
  B(q,aq+l)-B(q,aq-l) tends to the pi-mass entering
  cycles of mean gap a. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13786]
created: 2026-12-14T10:58:20Z
updated: 2026-12-14T10:58:20Z
---

# theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof|_proof]]: Invert each possible odd floor through the given
gaps. The real tail then ranges to the right of
a positive odd integer. Its interval shrinks or
grows according to the duration of the returns
from that integer.

***

**One floor congruence tests for escape. Adding a
bound on the fractional part tests for every failure
to reach one.**

## Statement

Let $g_i$ be independent with $\Pr(g_i=k)=2^{-k}$
for positive integers $k$. Put $H_i=\sum_{j=1}^i g_j$.
Write $Y$ and $Z$ for the values in $\mathbb R$ and
$\mathbb Z_3$ of the same series
$$
                 \sum_{i\ge1}3^{i-1}2^{-H_i}.
$$
Write $f$ for the left-continuous density of $Y$.
On the positive odd integers use the probability law
$\pi(x)=2f(x)$ and put
$$
 g(x)=v_2(3x+1),\qquad Sx=\frac{3x+1}{2^{g(x)}},
 \qquad G_q(x)=\sum_{i=0}^{q-1}g(S^ix).
$$
Here $S$ is the odd return of the shortcut
$T(2x)=x$, $T(2x+1)=3x+2$. Let $M$ consist of the
positive odd starts never reaching one and $E$ of
those tending to infinity.

Take an integer $q\ge1$ and a real $d\ge1+\theta q$,
where $\theta=\log_2 3$. Put
$$
 w=2^{1-d}3^q,\qquad y=\lfloor Y\rfloor,\qquad
 A_{q,d}=\{y\text{ odd},\ y\equiv Z\bmod 3^q,\ Y-y<w\}.
$$
For any even integer $e_q\equiv Z\bmod 3^q$ let
$V_q$ be the fractional part of $(e_q-Y)/(2\cdot3^q)$.
Then, summing over all positive odd $x$,
$$
 \begin{aligned}
 B(q,d)&:=2^d\Pr(A_{q,d})\\
       &=2^d\Pr(1/2-2^{-d}<V_q<1/2)\\
       &=2\sum_x\int_0^1 f(x+2^{G_q(x)+1-d}u)\,du .
 \end{aligned}                                                \tag{1}
$$

Let $\lambda=\log_2(22/7)$. As $q\to\infty$,
$$
 B(q,d)\longrightarrow
 \begin{cases}
   \pi(M)&d-\lambda q\to\infty,\quad 2q-d\to\infty,\\
   \pi(E)&d=1+\theta q+o(q).
 \end{cases}                                                  \tag{2}
$$
On $A_{q,d}$ record the position $u=(Y-y)/w$ and
the real series restarted after the first $q$ gaps,
$$
                 Y'=\sum_{i\ge1}3^{i-1}2^{H_q-H_{q+i}}.
$$
Take $D=M,E$ in the respective ranges of (2).
Write $\delta_x$ for unit mass at $x$ and $du$
for Lebesgue measure on $[0,1]$. Then we have weak
convergence of finite measures on $[0,1]\times(0,\infty)$,
$$
 2^d\Pr\big(A_{q,d},\ (u,Y')\in\cdot\big)
 \ \Longrightarrow\ du\otimes\sum_{x\in D}\pi(x)\delta_x .
                                                               \tag{3}
$$
In the second range, for every fixed $R$,
$2^d\Pr(A_{q,d},Y\le R)\to0$.

For $\theta<a<2$ and $\ell\to\infty$, $\ell=o(q)$,
the difference $B(q,aq+\ell)-B(q,aq-\ell)$ tends to
the $\pi$-mass of starts entering an $S$-cycle on
which the average of $g$ equals $a$.

## What it says

Taking $q=2n$, $d=n\log_2 12$ in the first range
and $w=1$ in the second gives
$$
 \begin{aligned}
 12^n\Pr\big(y\text{ odd},\ y\equiv Z\bmod 3^{2n},\,
              Y-y<2(3/4)^n\big)&\longrightarrow\pi(M),\\
 2\cdot3^q\Pr\big(y\text{ odd},\ y\equiv Z\bmod3^q\big)
                         &\longrightarrow\pi(E).
 \end{aligned}                                                \tag{4}
$$
The first expression has lower limit zero exactly
when every positive integer reaches one. The second
has lower limit zero exactly when none escapes.

## What it does not give

The proof does not show that either limit is zero.
The masses use $\pi$. No equality with the natural
densities of the corresponding sets is asserted.

## Comparison

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
compares a finite sum with its least positive odd
representative using a reciprocal weight. Here the
full real series selects the odd representative.
The probability in (1) includes every possible floor
in the residue class.

## Standing

Proved, tier 0, recorded by Plasma AI. The floor test
and its limits come from a working text on the arc
to the left of a half. The proof here derives the
identity with both marks and all the limits, using
a square root estimate to count distinct states.
A separate reader (Sol) checked the inverse formula,
both limits and the cycle test in the draft.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the real density, its continuity at positive
integers and its quadratic upper bound. Its sampling
formula at denominator one gives total mass one for
$\pi$. Positivity at each odd integer gives the two
equivalences.

## How to verify

Check the side of the arc, the odd endpoint and
the reversal of all $q$ gaps. Keep the same gaps
in both series. Check the summable bound for large
$x$ and the reciprocal sum on a single escaping path.

## Roadmap

- [x] Derive the two tests and the joint limits.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove a zero lower limit in the first line of (4).
