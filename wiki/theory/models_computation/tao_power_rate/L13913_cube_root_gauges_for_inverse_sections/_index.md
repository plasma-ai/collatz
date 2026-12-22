---
name: theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections
desc: |
  At each fixed gap slope above two, the inverse sections
  at almost every ternary unit have a cube-root correction
  to the dimension gauge. The finite estimate holds inside
  strict arrivals even to a moving target.
tags: []
sources: []
id: L13913
statement: |
  Fix s>2, theta=log_2 3, b=s-theta, D=(s H_2(1/s)-theta)/b.
  For positive gaps with running totals H_i put
  Y_n=sum_{i=1}^n 3^(i-1)2^(-H_i). Let E(v) be the real
  closure over n>=0 with H_i>=si for i<=n and Y_n=v mod 3^n.
  Write alpha=(D-log_2(s/(s-1))) ln 2, A=pi^2 s(s-1)/2,
  t_*=min_{a>0}(alpha a+3A/a^2)/b^(1/3).
  For each fixed s>2, for Haar almost every ternary unit v,
  the gauge r^D exp(t (log_2(1/r))^(1/3)) with natural exp
  gives zero Hausdorff measure for t<t_* and infinity
  for t>t_*. No assertion at equality.
  For sufficiently small fixed epsilon>0 let N=floor(epsilon L).
  Restrict interval lengths to [2^(-bL),2^(-bN/2)] and
  minimize the sum of their D powers over covers of E(v).
  This cost is exp(-Theta(L^(1/3))) for every lift of
  1-o(1) of the unit classes mod 3^L as L tends to infinity.
  The same holds retaining only n<=L and H_n<=sL.
  For odd z prime to three and X/z,L tending to infinity,
  this holds for 1-o(1) of strict arrivals v<=X at z of
  L13814 coprime to three in any odd class mod 2^(d+1),
  uniformly for 0<=d,L<=eta log_2(X/z) with eta as there.
  The lower proof uses the finite-place rational Subspace
  Theorem through L13848. No given integer is asserted typical.
  [map: positive shortcut and its odd returns]
status: proved
tier: 0
depends_on: [L13814, L13848]
created: 2026-12-16T10:51:38Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13913_cube_root_gauges_for_inverse_sections/_proof|_proof]]: Cover at future minima. In the reverse direction,
constrain the gaps in blocks of square length while
keeping the sum of the trit errors finite.

***

**At the dimension exponent the cost of covering the inverse
section still tends to zero. A cube root in the logarithm
determines the scale of the correction.**

## Inverse sections

Use the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$.
Fix $s>2$ and put
$$
 \theta=\log_2 3,\quad b=s-\theta,\quad
 g=s H_2(1/s),\quad D=(g-\theta)/b.
$$
Here $H_2$ is binary entropy and $0<D<1$. Use the offsets of
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826]]
with a ternary unit address $v$. For a finite list of positive
integer gaps $a_1,\ldots,a_n$ put
$$
 H_i=\sum_{j=1}^i a_j,\qquad
 Y_i=\sum_{j=1}^i3^{j-1}2^{-H_j}.
$$
Require $H_i\ge si$ for every $i\le n$ and $v\equiv Y_n\bmod 3^n$.
Let $E(v)$ be the real closure of all such $Y_n$, including zero
from the empty list. Write $E_L(v)$ for the finite set obtained
by requiring also $n\le L$ and $H_n\le sL$.

For a positive odd integer $v$, the gaps run backwards from
$v$ through odd returns. They give a source
$2^{H_n}3^{-n}(v-Y_n)$ reaching $v$ in $H_n$ shortcuts.
In fact these arrivals are strict in the sense of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]].

## The gauge

Put
$$
 \lambda=\log_2(s/(s-1)),\qquad \alpha=(D-\lambda)\ln2,\qquad
 A=\pi^2s(s-1)/2,
$$
$$
 t_*=\frac{1}{b^{1/3}}\min_{a>0}\{\alpha a+3A/a^2\}
     =\frac{3\alpha}{2b^{1/3}}(6A/\alpha)^{1/3}.
$$
For each fixed $s>2$, for Haar almost every unit $v$ of
$\mathbb Z_3$, the following holds simultaneously in $t$.
With ordinary diameter and the gauge
$\psi_t(r)=r^D\exp\{t(\log_2(1/r))^{1/3}\}$ near zero,
$$
 \mathcal H^{\psi_t}(E(v))=
   \begin{cases}0&t<t_*,\\ \infty&t>t_*.\end{cases}           \tag{1}
$$
The exponential has base $e$ and the logarithm inside it has
base two. There is no assertion at $t=t_*$. In particular the
Hausdorff dimension is $D$.
The lower bound uses the finite-place rational Subspace Theorem
through the trit estimate of
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|L13848, sections 2 and 3]].

## Finite scales

Fix a sufficiently small $\epsilon>0$ depending on $s$.
For positive integers $L$ set $N=\lfloor\epsilon L\rfloor$.
Let $Q_L(A)$ be the infimum of $\sum_I |I|^D$ over covers
of $A$ by intervals with $2^{-bL}\le |I|\le2^{-bN/2}$.
For some $0<c<C$ depending on $s,\epsilon$,
$$
 e^{-C L^{1/3}}\le Q_L(E_L(v))\le Q_L(E(v))
                   \le e^{-c L^{1/3}}.                       \tag{2}
$$
This holds for every lift of a fraction $1-o(1)$ of unit
classes modulo $3^L$ as $L\to\infty$. The exceptional fraction
for the upper bound alone is $O(\exp(-c' L^{1/3}))$ for some
$c'>0$. Haar almost every unit satisfies (2) for all sufficiently
large $L$.

Take any positive odd $z$ prime to three. Among the strict
arrivals $v\le X$ at $z$ as in L13814 with $3\nmid v$
and $v$ in any one odd class modulo $2^{d+1}$, a fraction
$1-o(1)$ satisfy (2). This is a joint limit $X/z\to\infty$,
$L\to\infty$, uniform over $z$, the class and integers
$0\le d,L\le\eta\log_2(X/z)$ for $\eta$ of L13814 (1).

## Roadmap

The sampled address is $v$. Even if the target $z$ is fixed,
this conclusion does not give (1) or (2) at $z$. Every prescribed
positive integer could belong to the Haar exceptional set.
