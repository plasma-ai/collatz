---
name: theory/models_computation/tao_power_rate/L13819_roots_near_one_and_entry_times/_proof
desc: |
  Two separated coefficients force roots.
  Conversely, short entry times bound an exponential moment
  and give a disc without roots.
tags: []
sources: []
created: 2026-12-13T02:48:20Z
updated: 2026-12-13T03:00:06Z
---

# theory/models_computation/tao_power_rate/L13819_roots_near_one_and_entry_times/_proof

[[theory/models_computation/tao_power_rate/L13819_roots_near_one_and_entry_times/_index|..]]

***

## 1. Position in a word

Write $S$ for the odd return map and $h_s(y)$ for the
number of shortcut steps from positive odd $y$ through
$s$ odd returns. Thus $T^{h_s(y)}y=S^s y$ for
$T(2x)=x,\ T(2x+1)=3x+2$. Write $\delta_h$ for unit
mass at $h$. The coefficient measure of $2^{-126s}A_s$
differs in summed absolute error $O(2^{-s/3})$ from
$$
 \sum_{y\ge1\ {\rm odd}} B(y,2^{h_s(y)-2s})\,\delta_{h_s(y)},
 \qquad B(y,a)=\frac1a\int_0^a f(y+u)\,du
                  \asymp\frac1{y(y+a)} .                      \tag{3}
$$
Indeed use [[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_proof|L13813 proof]],
(5) and (6) at $L=2s$, with its real density $f$. The
positive output condition is automatic since $3^s<4^s$.
The cut at the $s$th one from the right leaves a suffix
of length $h=n-i_{q-s+1}$. Its summand in (5) is precisely
the coefficient at $h$. The proof of (6) sums absolute
errors over $h\le3s$ and bounds both tails for $h>3s$,
including lengths beyond $n$.

Every odd return divides by at least two, and $3y+1\le4y$.
Hence $s\le h_s(y)\le2s+\log_2 y$ and each weight in
(3) is comparable to $y^{-2}$. In particular
$A_s(1)\asymp2^{126s}$ for all sufficiently large $s$.
From now on take $s\ge s_0$ with $s_0$ large enough for
this bound and a fixed positive lower bound on $p_{2s}$
from $y=1$, where $p_h=[z^h]A_s(z)/A_s(1)$.

If every start reaches one, each fixed $y$ eventually gives
$h_s(y)=2s+O_y(1)$. Thus $h/s$ under $p_h$ converges in
probability to two by the summable majorant in (3).
Since $s\le h\le128s$ on the support,
$A_s(e^{w/s})/A_s(1)\to e^{2w}$ locally uniformly in $w$.
Bounded $r$ would force $\zeta\to1$ with $s\log\zeta$
bounded on the branch near one. This proves $r_s\to\infty$.

## 2. Two separated coefficients

If a miss exists choose the least positive one, necessarily
odd and greater than one. Call it $y$. Since no iterate
is smaller, [[theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_index|L13818]]
at time $h_s(y)$ gives $h_s(y)\le8s/5$. Thus for all
sufficiently large $s$ we have $p_{h_s(y)}\gg y^{-2}$
by (3), separated from $p_{2s}$ by at least $2s/5$ positions.

We will also use a finite version. For any odd $y>1$
with $s\le\tau(y)$,
$$
         2-h_s(y)/s\ \ge\ 2/5-O((1+\ln y)/s).                 \tag{4}
$$
There is no departure from one. By the product identity (3)
and the strict descent argument in [[theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_proof|L13818 proof]],
$$
          2^{5h_s(y)-8s}(S^s y/y)^5\ll1 .
$$
Indeed departures from three and five can each occur
at most once. The product on the remaining odd sites is
at most $11/6$ by removing simple laps as in that proof.
Since $S^s y\ge1$, this gives (4).

## 3. The reciprocal product

Put $u=s^2(z+1/z-2)$. Factor the polynomial to obtain
$$
 Q_s(u)=\frac{A_s(z)A_s(1/z)}{A_s(1)^2}
    =\prod_{\zeta\ne0}
       \left(1-\frac{u}{s^2(\zeta+1/\zeta-2)}\right).
$$
Each original nonzero root gives one factor, even when
two roots give the same denominator. The denominator
has modulus $r^2$. For $|u|=t^2$,
$$
    |\ln|z||\le2\,{\rm asinh}(t/(2s))\le t/s ,
$$
since $|z+1/z-2|\ge |z|+1/|z|-2$. Thus $|Q_s(u)|\le e^{128t}$
by the span of the exponents. On the circle $|u|=4t^2$ the
mean of the logarithm of the modulus of each factor is
$\max(0,\ln(4t^2/r^2))$ by the circle mean formula.
Consequently
$$
             \#\{r\le t\}\ll t,\qquad
             \sum_{r>t}r^{-2}\ll 1/t,                          \tag{5}
$$
the second bound by doubling intervals.

Under a miss set $z=\exp(2\,{\rm asinh}(t/(2s)))$ for
$1\le t\le s$. Keep the term $p_{2s}p_{h_s(y)}z^{2s-h_s(y)}$
from the two separated positions. Then
$$
 \frac25t-O_y(1)-O(t^3/s^2)
 \le \ln Q_s(t^2)\le\sum_r\ln(1+t^2/r^2).                     \tag{6}
$$
Integrate against $dt/t^2$ from one to $R$. The left
gives $(2/5)\ln R-O_y(1)$. A root at $r\le R$ contributes
at most
$$
             \int_0^\infty\ln(1+t^2/r^2)\frac{dt}{t^2}
                    =\frac\pi r
$$
by parts. The remaining roots cost at most
$R\sum_{r>R}r^{-2}=O(1)$. This proves (1), enlarging the
additive constant for bounded $s$.

For the unweighted count take $t=R/K$ with a large
absolute $K$. The left side of (6) is at least $t/4$
for sufficiently large $R$ depending on $y$. The roots
above $Kt$ cost $O(t/K)$ by (5). Those below $t/K$
cost $O(t\ln(K)/K)$ by summing (5) on successive halving
intervals. Take $K$ large enough that at least $t/8$
remains. Each remaining term is at most $\ln(1+K^2)$.
This proves the claimed linear lower bound and hence
the converse to the unboundedness criterion.

## 4. Growing scales

Write $D$ for the right side of (2), including the one.
The maximum exists since $F(N)/\ln y\to0$ as $y\to\infty$.
Fix $s_0\le s\le N$ and $t=F(s)/(2000D)$. On $|u|=t^2$
put $v=s|\ln|z||\le t$. Then
$$
 |Q_s(u)|\le M(v)M(-v),\qquad
 M(a)=\sum_h p_h e^{(2-h/s)a}.
$$
For $y>1$ put $k=\min(\tau(y),s)$. After entry each
return takes two steps. Hence
$$
 -\frac{\log_2 y}{s}\le 2-h_s(y)/s
       \le k/s\le F(k)/F(s)\le D\ln y/F(s).
$$
At one the deficit is zero. Thus the weights of (3)
on $h\le128s$ give $O(1)$ in either sum, by the majorant
$O(y^{-3/2})$. The error contributes $O(2^{-s/3}e^{126t})$,
bounded since $t\le s/2000$. The circle mean argument of
(5) now gives $r_s\gg t$. This bounds the left side of
(2) by a constant times $D$.

Conversely choose a maximizing $y$ for $D$ and set
$s=\min(\tau(y),N)$. We need only treat $F(s)/\ln y$
above a sufficiently large absolute constant. Then
$s\ge F(s)$ gives $s\ge s_0$, (4) gives $2s-h_s(y)\ge s/3$
and the error in (3) is negligible beside $y^{-2}$.
Take $t=C\ln y$ with $C$ a large absolute constant,
choosing the threshold for $F(s)/\ln y$ so that $t\le s$.
The same term as in (6) gives
$$
 t\ll\ln Q_s(t^2)\le t^2\sum_r r^{-2}\ll t^2/r_s .
$$
Indeed $2\,{\rm asinh}(t/(2s))\ge t/(2s)$ and the loss
in the logarithm of the coefficient product is at most
$2\ln y+O(1)$. The final bound uses (5) from $r_s/2$.
Therefore $r_s\ll\ln y$, proving the other direction of (2).
