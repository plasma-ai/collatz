---
name: theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_proof
desc: |
  Short inverse paths to the prescribed class put
  every unit of large weight near a dyadic position.
  Following the forward inequalities forces that
  position to be zero. Doubling then recovers the
  exact scale, even with the constant bound on the
  selected labels above the square root.
tags: []
sources: []
created: 2026-12-14T13:53:53Z
updated: 2026-12-14T13:53:53Z
---

# theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_proof

[[theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_index|..]]

***

Use the notation of the statement. The only input
about trajectories is
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]],
including its construction at a specified length.
For the upper bound we take $F=G=\max$. For the
lower bound it suffices to take both sums, since the
maximum of nonnegative numbers is at most their sum.

## 1. The finite problems

At $y\equiv2,8\bmod9$ the solutions of $D_1z=y$ are
the three lifts of $(2y-1)/3$ modulo $Q/3$. They are
units since $2y-1$ is divisible by three just once.
Conversely $D_1z$ lies in one of these two classes
whenever $z$ is a unit.

Start at $Q-1$ with weight $1/(Q-1)$. Allow finite
paths with the following moves from $y$.

- Go to $2y$ modulo $Q$ and halve the weight.
- At $y\equiv2,8\bmod9$ one may also go to the ordinary
  integer $(2y-1)/3$ and multiply the weight by $3/2$.

The product of the weight and the positive representative
never increases. Take at each site the supremum of the
weights received, zero for an empty set. Include the
path of length zero. The weights are finite and extending
paths gives the last two rows of (1) with $G=\max$.
Deleting the last move gives the forward inequality
with the maximum, since $a(x)\ge3/2$. The initial weight
also satisfies that bound since $D_1(Q-1)=Q-1$.
Divide by the largest weight. This proves feasibility,
and compactness gives both minima.

For (3) there is at least one capped unit since $E$
meets the last $3^k\le Q/9$ representatives, all above
$n$. Doubling cycles through all units. Indeed
$4^{3^j}-1$ is divisible by three exactly $j+1$ times.
This follows by induction since $v^2+v+1\equiv3\bmod9$
for $v\equiv1\bmod3$. As two has order two modulo
three, its order modulo $Q$ is $2\cdot3^{p-1}$,
the number of units.
Iterating the doubling inequality up to a capped unit
bounds every unit weight at this fixed $p$. At any
maximum $M=w(x)$ the sum rule gives
$$
              w(D_1x)\ge M/(2a(x))\ge 3M/10
$$
since $\ell(x)\ge3$. The image is always a unit,
so the whole feasible set is bounded.

The set is closed and contains a nonzero vector by
rescaling the construction above. It is closed under
coordinatewise maximum. Each comparison bounds one
entry above by a nonnegative linear combination of
entries, and the caps are individual. A maximizer
$W$ of the sum therefore dominates every feasible
vector, since otherwise taking the maximum with that
vector would increase the sum. This also gives uniqueness.
Every normalized vector satisfying (1) has positive
objective $H$, since otherwise all positive multiples
would be feasible in this bounded program. Dividing it
by $H$ gives a vector bounded by $W$. Conversely
$W/\max_x W(x)$ has objective at most $1/\max_x W(x)$.
This proves (3).

## 2. Short paths from a prescribed class

Put $\theta=\log_2 3$, $\nu=2-\theta$ and
$R=\lfloor .01L\rfloor$. Let $t$ be any positive unit.
Choose $1\le l\le4$ with $2^l t\equiv1\bmod3$ but
$2^l t\not\equiv1\bmod9$. The two exponents giving
one modulo three differ by two, so at most one gives
one modulo nine. Thus
$$
                  z=(2^lt-1)/3
$$
is a positive odd unit with $T^lz=t$, even when $t$
is even. In fact $Tz=2^{l-1}t$.

Choose any unit class $c'\bmod3^k$ and take
$$
             Q^{.001}z\le X<2Q^{.001}z .
$$
For all sufficiently large $p$ we have
$X/z\ge2^{2^{256}}$ and
$k\le 2^{-36}\log_2(X/z)$ since $2^{-10}<.001$.
By [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
some positive odd $u\equiv c'\bmod3^k$ in $(X/4,X)$
reaches $z$ within $3\log_2(u/z)/\nu$ ordinary steps.
An ordinary odd step to $3x+1$ and the next halving
make one shortcut, so this also bounds the number of
shortcuts. Append the $l$ steps to $t$. The total $r$
satisfies
$$
             r\le4+3(.001L+1)/\nu\le R
$$
eventually, since $\nu>1/3$. All sites are units as
$u$ is a unit and $T$ preserves units.

**A start close to $X$.** If also $z\to\infty$, then
for any fixed $0<\epsilon<1$ we can require
$X/(1+\epsilon)<u<X$. We detail the extra information
from [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_proof|L13782, Section 4]].
Its intermediate odd target $Z$ satisfies
$0<\log_2(Z/z)<2^{249}$. Put $s=\log_2(X/Z)$,
so $s\to\infty$ uniformly in the specified range.
For **each** integer
$$
       s/\nu-\sqrt s\le j\le s/\nu,\qquad
       h=\lfloor s+\theta j\rfloor ,
$$
the positive lower bound there before summing over $j$
gives a start in the prescribed class. Its $j$ odd
returns to $Z$ use $h$ halvings. Each return sends odd
$x$ to the odd part of $3x+1$. Write $g_i$ for the
numbers of halvings in those returns in inverse order,
and $H_i=g_1+\cdots+g_i$. The construction gives
$$
   u=2^h(Z-Y_j)/3^j,\qquad
   0<Y_j=\sum_{i=1}^j3^{i-1}2^{-H_i}<2^{14}+1 .
$$
The ordinary time bound holds for each such word,
including the segment from $Z$ to $z$. Hence
$$
       u/X=2^{-\{s+\theta j\}}(1-Y_j/Z).
$$
Put $\tau=\tfrac12\log_2(1+\epsilon)$. We can choose
$j$ with $\{s+\theta j\}<\tau$. Indeed $\theta$ is
irrational by unique factorization. Pigeonholing its
multiples modulo one gives an integer $a>0$ with
$0<\eta=\min_{b\in\mathbb Z}|a\theta-b|<\tau$.
The points $ia\theta\bmod1$ for
$0\le i\le\lfloor1/\eta\rfloor$ have all circular gaps
at most $\eta$. The allowed interval for $j$ has length
$\sqrt s\to\infty$, so the phases $\{s+\theta j\}$
contain a translate of this set. Thus the first factor
in $u/X$ can be taken greater than $(1+\epsilon)^{-1/2}$.
Since $Z>z\to\infty$, the second factor also exceeds
this bound eventually. This proves the sharper interval
with the same $k$ and $R$.

## 3. Following the inverse choices

Start at a unit representative $t$ and use the steps
of Section 2 in reverse. For an even step double the
current label. For an odd step take a preimage under
$D_1$ of largest weight. After $i$ odd inversions
the label agrees with the actual integer on the path
modulo $3^{p-i}$. Doubling preserves agreement and
solving $3x=2y-1$ loses at most one trit. Since
$p-R\ge\max(k,2)$ for large $p$, the comparison modulo
nine is always available at an odd inversion and the
last label $v$ is in $c'\bmod3^k$.

Even with the sum rule the largest of three weights
is at least half the current weight. If $b$ of the
$r$ steps are odd, we have
$$
 \begin{aligned}
 w(v)&\ge 2^{-r}w(t),\\
 2^rt&=3^b u+P\equiv3^b v+P\pmod Q,\qquad
                 0\le P\le3^r-2^r .
 \end{aligned}                                                \tag{4}
$$
For the inverse maximum rule the first bound improves
to $3^b2^{-r}w(t)$. To check the numerator, start at
zero and append a forward letter $e\in\{0,1\}$ after
$i$ steps. The numerator changes to $3^eP+e2^i$,
giving the bound by induction. The modular path has
the same letters, whether or not the positive
representatives have those parities.

## 4. Locating the units of large weight

Work on a sequence with $p\to\infty$ and a normalized
vector at each $p$. Suppose one of $A(w),B(w)$ stays
below a fixed $C$. All estimates here use that same
objective. Apply (4) with $c'=c$ and $X=Q^{.001}z$.

For $A$, if $w(t)\ge Q^{-.08}$, then
$w(v)\ge Q^{-.09}$ and $v\le C Q^{.09}$. Thus
$0<3^b v+P<Q^{.12}$ since $.09+.01\theta<.12$.
For $B$, if $w(t)\ge Q^{-.48}$, then
$w(v)\ge Q^{-.49}>C/n$ eventually, forcing $v<n$.
This gives $0<3^b v+P<Q^{.52}$ since $.5+.01\theta<.52$.

With $\alpha=.12$ or $.52$ respectively, (4) gives
$$
     t/Q=d+\frac{3^b v+P}{2^r Q},\qquad
          d\in[0,1)\cap 2^{-R}\mathbb Z .
$$
Indeed the numerator is positive and less than $Q$,
so $d=2^{-r}\lfloor2^rt/Q\rfloor$, with $t<Q$.
The error is positive and below $Q^{\alpha-1}$.

We claim that for unit representatives
$$
 \begin{aligned}
 A(w)\le C,\quad w(t)\ge Q^{-.03}&\ \Longrightarrow\ t\le Q^{.12},\\
 B(w)\le C,\quad w(t)\ge Q^{-.44}&\ \Longrightarrow\ t\le Q^{.52}.
 \end{aligned}                                                \tag{5}
$$
Follow the forward sum inequality for $\lceil .02L\rceil$
steps, choosing a successor of weight at least one third
of the current weight. This is possible since
$1/2+a(x)\le13/6<3$. Both successors preserve units.
The preceding approximation applies throughout, since
$.03+.02\theta<.08$ and $.44+.02\theta<.48$.
Write $d_i$ for the successive dyadics and $e_i$ for
the chosen letters. The modular equations imply
$2d_{i+1}-3^{e_i}d_i$ is within $5Q^{\alpha-1}+1/Q$
of an integer. This is less than $2^{-R}$, so the
difference is an integer. A nonzero $d_i$ with reduced
denominator $2^a$, $a>0$, forces $d_{i+1}$ to have
reduced denominator $2^{a+1}$ since $3^{e_i}$ is odd.
There are more than $R$ steps. Thus $d_0=0$, proving (5).

## 5. Recovering the exact scale

Fix $\delta>0$ and let $t$ be any unit representative
with $w(t)\ge\delta$. For $A$ we have $t\le Q^{.12}$.
For $B$ double $\lfloor .43L\rfloor$ times. The weights
remain at least $\delta Q^{-.43}\ge Q^{-.44}$ eventually.
By (5) every label is at most $Q^{.52}$,
so no doubling wraps. Hence $t\le2Q^{.09}$ in this case.

In both cases put $t'=2^R t$. The $R$ doublings from
$t$ have no wrap and
$$
         \tfrac12 Q^{.01}\le t'\le Q^{.13},\qquad
                  t'w(t')\ge t w(t).
$$
Apply Section 2 to $t'$ with its corresponding
$z=(2^l t'-1)/3$, so $z$ lies between $t'/3$ and
$16t'/3$. For $A$ use $X=Q^{.001}z$ and $c'=c$.
For $B$ fix $0<\epsilon<1$ and choose $d\ge0$ integral
so that
$$
      Q^{.001}z\le X=(1+\epsilon)n2^{-d}<2Q^{.001}z .
$$
This is possible since $Q^{.001}z=o(n)$. Use
$c'=2^{-d}c\bmod3^k$ and the sharper interval of
Section 2, available since $z\to\infty$. It gives
$n<2^d u<(1+\epsilon)n$.

Follow (4) from $t'$. Every chosen label has weight
at least $\delta 2^{-2R}\ge\delta Q^{-.02}$, so by
(5) its representative is at most $Q^{.52}$.
The other two lifts at any odd inversion differ from
the chosen one by at least $Q/3$. Their weights are
below $Q^{-.03}$ by (5) in either case. Thus the
chosen weight is at least $3/2-2\delta^{-1}Q^{-.01}$
times the preceding one, even with the sum rule.
There are at most $R$ such factors, with
$RQ^{-.01}\to0$. Consequently
$$
                    w(v)\ge(1-o(1))3^b2^{-r}w(t').
$$
Both $2^rt'$ and $3^b v+P$ are positive and below $Q$,
by $t'\le Q^{.13}$, $v\le Q^{.52}$ and $r\le R$.
Thus (4) gives equality and $v=u$. Also
$$
      \frac{P}{2^rt'}\le\frac{(3/2)^r}{t'}
                    \le 2Q^{.01(\theta-2)}=o(1).
$$
It follows that
$$
          u w(u)\ge (1-o(1))t'w(t')\ge (1-o(1))t w(t).
$$
For $A$ this is a lower bound on the objective. For
$B$ the last $d$ doublings end in $E$ without wrap
since $(1+\epsilon)n<Q$ eventually. Hence
$$
          B(w)\ge n w(2^d u)
                 \ge \frac{u w(u)}{1+\epsilon}.
$$
In particular all units with weight at least $\delta$
are bounded independently of $p$, taking a fixed
$\epsilon$ for $B$.

## 6. From a maximum to an ordinary miss

Take a subsequence of minimizing vectors along which
the chosen minimum tends to its lower limit $M$,
assuming that limit finite. By diagonal extraction in
$[0,1]$ the weights converge at each fixed integer $t>0$ to
values $w_*(t)$. For every fixed unit $t$ we have
$$
                         t w_*(t)\le M .
$$
This is immediate at zero weight. Otherwise use Section 5
with $\delta=w_*(t)/2$ and, for $B$, let $\epsilon$
decrease to zero after taking the limit.

For a fixed unit $t$ one of $D_0t,D_1t$ equals $Tt$
for large $Q$. The other is $Q/2+O_t(1)$ because its
numerator is odd. It is a unit, so its weight tends to
zero by (5). The forward inequality then propagates
positive limiting weight to $Tt$. At one the least odd
representative above one is $1+2Q$, so
$$
           w_*(1)\le\tfrac32 w_*(2),\qquad
           w_*(2)\le\tfrac12 w_*(1).
$$
Thus $w_*(1)=0$. Every fixed unit of positive limiting
weight misses one.

Choose $x$ with $w(x)=1$, allowing $3\mid x$.
The unit $y=D_1x$ has $w(y)\ge3/10$ by Section 1.
It is bounded by Section 5, so pass to a subsequence
with $y$ fixed. We show that $w(D_0x)\to0$.
Otherwise take a further subsequence with
$w(D_0x)\ge\delta>0$ and choose a fixed $N$ with
$2^{-N}<\delta/2$. Iterating the forward sum gives
$$
 \delta\le 2^{-N}+\tfrac53\sum_{i=1}^N
                         2^{1-i}w(D_1 D_0^i x).
$$
Some fixed $1\le i\le N$ therefore has
$y'=D_1D_0^i x$ of weight bounded below on a
subsequence. This too is a bounded unit, so fix it
by extraction. But
$$
             2y-1\equiv 2^i(2y'-1)\pmod Q
$$
would then be equality for large $Q$, impossible by
parity. It follows that $a(x)w(y)\ge1-o(1)$.

Since $y\equiv2\bmod3$, the integer $q=(2y-1)/3$
is positive and odd, with $Tq=y$. It misses one
because $w_*(y)>0$. In particular $q>1$, and $q$
may be divisible by three. We have
$\ell(x)\equiv q\bmod Q/3$, so $\ell(x)\ge q$ for
large $Q$. Hence $a(x)\le y/q$ and
$$
                     M\ge y w_*(y)\ge q\ge m .
$$
Thus if there is no miss, neither objective can have
a bounded subsequence of minima.

## 7. The upper bound from a miss

If $m<\infty$, set $w(x)$ equal to the largest $m/h$
over positive misses $h\equiv x\bmod Q$, or zero if
there are none. The least such $h$ realizes the largest
ratio in each nonempty class. The maximum weight is one.
Doubling any miss gives a miss and halves this ratio.
At an even miss the forward halving gives twice the ratio.
At an odd miss $h$ we have $h>1$, so
$Th/h=(3+1/h)/2\le a(x)$. This proves the forward
maximum inequality.

At $y\equiv2,8\bmod9$ with positive weight take a
miss $h$ realizing that weight. The positive odd unit
$(2h-1)/3$ maps to $h$, so it too misses one. Its
ratio exceeds $3m/(2h)$ and its label is one of
the three preimages of $y$. Thus the inverse maximum
inequality holds as well. Since $h\ge x$ whenever
$h$ represents $x$, both objectives are at most $m$.
Together with Section 6 this proves (2) in all cases.
