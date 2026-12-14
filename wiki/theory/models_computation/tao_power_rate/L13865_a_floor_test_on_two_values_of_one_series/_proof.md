---
name: theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof
desc: |
  Invert each possible odd floor through the given
  gaps. The real tail then ranges to the right of
  a positive odd integer. Its interval shrinks or
  grows according to the duration of the returns
  from that integer.
tags: []
sources: []
created: 2026-12-14T10:58:20Z
updated: 2026-12-14T10:58:20Z
---

# theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof

[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|..]]

***

Use the notation of the statement. By
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, opening and §§4–6]],
$Y$ is finite almost surely, $f$ is continuous at
each positive integer, $0<f(v)\ll(1+v)^{-2}$ for
$v>0$, and $\pi$ has total mass one. The series
converges in $\mathbb Z_3$ since its $i$th term is
divisible by $3^{i-1}$ there.

## 1. The floor and the tail

The odd integers congruent to $Z$ modulo $3^q$ are
$e_q+(2j+1)3^q$ for $j\in\mathbb Z$. Thus the arc in
(1) asks for such an integer in $(Y-w,Y)$. Since
$w\le1$ and $Y>0$, any such integer is positive
and equals $\lfloor Y\rfloor$. Conversely on
$A_{q,d}$ this floor works unless $Y$ is an
integer, a null event.

Fix the first $q$ gaps, put $h=H_q$ and let $U_q$
be the partial sum through these gaps. Then
$$
 Z\equiv U_q\bmod 3^q,\qquad
 Y=U_q+3^q2^{-h}Y',
$$
where $Y'$ is independent of these gaps with density
$f$. For each positive odd $y\equiv U_q\bmod 3^q$,
start at $y$ and apply in order the maps
$$
                  z\longmapsto (2^{g_i}z-1)/3,
                     \qquad i=1,\ldots,q .
$$
At step $i$ the current $z$ is congruent modulo
$3^{q+1-i}$ to $2^{-g_i}(1+3U)$ where $U$ is the
sum on gaps $g_{i+1},\ldots,g_q$ restarted at zero
total. This holds initially by the choice of $y$.
The numerator $2^{g_i}z-1$ is positive, odd and
divisible by three. Dividing gives a positive odd
integer congruent to $U$ modulo $3^{q-i}$, proving
the induction. Its return gap is exactly $g_i$
since its image $z$ is odd.

The result is
$$
       x=2^h(y-U_q)/3^q,\qquad S^qx=y,\qquad G_q(x)=h.
$$
Conversely each positive odd $x$ gives one such
pair of a list and an endpoint by reversing its
first $q$ return gaps and taking $y=S^qx$. Indeed
the same affine identity gives the congruence.

For this pair the floor test is, up to null endpoints,
$$
 x<Y'<x+L_x,\qquad L_x=2^{G_q(x)+1-d},\qquad
 u=\frac{Y-y}{w}=\frac{Y'-x}{L_x}.
$$
Different floors for the same list give disjoint
events. The list has probability $2^{-h}$, and
$2^d2^{-h}L_x=2$. Thus for any bounded continuous
test $F$ on $[0,1]\times(0,\infty)$,
$$
 2^d\mathbb E[{\bf1}_{A_{q,d}}F(u,Y')]
   =2\sum_x\int_0^1 F(u,x+L_xu)f(x+L_xu)\,du .              \tag{5}
$$
Take the integrand on the left to be zero off the
event. The choice $F=1$ proves (1).

Each term on the right is $O(\|F\|_\infty x^{-2})$
because the interval extends to the right. For
fixed $x$ the term tends to
$\pi(x)\int_0^1 F(u,x)\,du$ if $L_x\to0$, by
continuity. If $L_x\to\infty$ it tends to zero
by the bound $2\|F\|_\infty/L_x$ from integration
of the density. The summable bound allows these
limits to be taken term by term.

## 2. Return times

Write $x_i=S^ix$. Multiplication gives
$$
 G_q(x)-\theta q
   =\log_2(x/x_q)+\sum_{i=0}^{q-1}\log_2(1+1/(3x_i)).       \tag{6}
$$
If $x$ reaches one then $G_q(x)=2q+O_x(1)$ since
$g(1)=2$. If $x\in M$, every $x_i$ is at least seven
since $S(3)=5$ and $S(5)=1$. Hence
$2^{G_q(x)}x_q=x\prod_{i<q}(3+1/x_i)\le x(22/7)^q$.
This gives $L_x\to0$ on $M$ and $L_x\to\infty$ off
$M$ in the first range of (2).

On entering any cycle of mean gap $a$ one has
$G_q(x)=aq+O_x(1)$, with $a>\theta$ by (6) over
one period. All other paths escape, since a
repetition forces periodicity from that point on.
For an escaping path we claim
$$
                       \sum_{i\ge0}1/x_i<\infty .            \tag{7}
$$

Indeed all its shortcut states are distinct.
For $b\ge1$ let $m_b$ count these states in
$I_b=[2^b,2^{b+1})$. Write $J_b(z)$ for the number
of odd departures in $b$ shortcut steps from $z$.
On the integers of $I_b$ the parity words of length
$b$ occur once each. To see this, changing an input
by $2^j$ preserves the first $j$ parities and changes
its image after $j$ steps by $3^{J_j}$, an odd
number. Thus each successive input bit selects one
of the two next parities.

For integer $z\in I_b$,
$T^bz/3^{J_b(z)}\le 2^{-b}z+1<3$, since each step
halves the normalized value and adds at most $1/2$.
The $m_b$ images after $b$ steps on our path are
distinct positive integers. Therefore
$$
 \frac23 m_b^{3/2}
 \le\sum_{j=1}^{m_b}\sqrt j
 \le\sum_{z\in I_b\cap\mathbb Z}\sqrt{T^bz}
 \le\sqrt3(1+\sqrt3)^b .
$$
Since $(1+\sqrt3)^2<8$, the series
$\sum_b 2^{-b}m_b$ converges. This proves (7).
Consequently the sum in (6) stays bounded while
$x_q\to\infty$. Thus $G_q(x)-\theta q\to-\infty$
on escape, with no assumption on the rate of growth.

## 3. The limits

In the second range of (2) we have $L_x\to0$ on
$E$ and $L_x\to\infty$ on every cycle basin.
Together with the first range this proves (3)
by (5), hence (2). Restricting to $Y\le R$ in
the second range keeps only terms with $x_q\le R$.
Each fixed escape eventually fails this condition.
The other terms vanish in the limit even without
the restriction, so the same domination applies.

At $d=aq\pm\ell$ with $\theta<a<2$ both widths
are admissible for large $q$. Escapes and cycles
of mean gap below $a$ give $L_x\to0$ for both
signs. Cycles above $a$ give $L_x\to\infty$ for
both. On the basin of a cycle of mean gap $a$,
the plus sign gives $L_x\to0$ and the minus sign
gives $L_x\to\infty$. Subtracting gives the
claimed mass.

For $q=2n$ and $d=n\log_2 12$ we have
$$
 w=2(3/4)^n,\qquad d-\lambda q=n\log_2(147/121),
 \qquad 2q-d=n\log_2(4/3).
$$
Here $w\le1$ for $n\ge3$. For $d=1+\theta q$ we
have $w=1$, so the fractional part condition is
automatic. This proves (4). Every positive odd
integer has positive $\pi$-mass, and every positive
even integer reaches its odd part by halving.
The two equivalences follow.
