---
name: theory/models_computation/L13780_rational_products_and_injective_orbits/_proof
desc: |
  A bound on changes of the maximum offset controls the sum over
  large predecessors. Counting distinct images controls the starts.
  The limit counts each cycle and each escaping component once.
tags: []
sources: []
created: 2026-12-12T02:18:14Z
updated: 2026-12-12T02:18:14Z
---

# theory/models_computation/L13780_rational_products_and_injective_orbits/_proof

[[theory/models_computation/L13780_rational_products_and_injective_orbits/_index|..]]

***

All vertices are positive odd integers unless otherwise specified.
Write $Sx=(3x+1)/2^{v_2(3x+1)}$, $c(x)=\log(1+1/(3x))$ and
$V=\{3,5,7,\ldots\}$. Logs are natural unless marked. A path pays
$c$ at each departure, with multiplicity. Let $L_n(y)$ be the largest
cost of a path of at most $n$ steps ending at $y$. We first justify
the maximum and the finite calculation of its exponential.

## 1. Rational tables

The forward map along a path with given gaps $a=v_2(3x+1)$ is affine.
Call its constant term the offset. At an endpoint $y$, one minus the
offset divided by $y$ is the product of $3x/(3x+1)$ over departures.
Indeed the product telescopes to the initial value times the slope,
divided by $y$. Thus the largest offset is
$Q_n(y)=y(1-\exp(-L_n(y)))$.

Start with $Q_0=0$. To compute $Q_{n+1}(y)$ take the maximum of zero
and the following finite list
$$
 2^{-a}(1+3Q_n(x)),\quad x=(2^a y-1)/3,\quad
 a\ge1,\quad 2^ay\equiv1\bmod3,\quad 2^a\le12(3/2)^n .
 \tag{1}
$$
Every integral inverse here is positive and odd with $Sx=y$.
The bound on an offset at length at most $n$ is $(3/2)^n-1$,
by induction on the last edge. Omitted terms are less than $1/4$.
When $3\nmid y$ one of $a=1,2$ gives at least $1/4$, and when
$3\mid y$ there is no inverse. This proves the recursion. In particular
$0\le Q_n(y)<y$, and $Q_n$ is rational and depends only on
$y\bmod 3^n$. For the last assertion, the inverse in (1) loses
just one ternary digit. Both $Q_n$ and $L_n$ increase weakly with $n$.

Put $V_n=Q_n-Q_{n-1}$ for $n\ge1$, and take normalized counting
measure on classes modulo $3^n$. With $r=97/100$,
$$
 \|V_n\|_{3/2}
 \le \tfrac13\left(\frac{\sqrt3}{2^{3/2}-1}\right)^{2n/3}
 \le r^n/3 .                                                     \tag{2}
$$
When $V_n(y)>0$ a maximizing path has length $n$. Deleting its
first edge subtracts $3^{n-1}2^{-H}$ from the offset, where $H$
is the sum of its gaps. This bounds the increase from above. Each
word of $n$ gaps is possible on one class of endpoints modulo $3^n$,
since successive inversion fixes one new ternary digit each time.
Bound the $3/2$ power of the maximum by the sum of the powers over
all words. The mean is at most
$3^{-n}3^{3(n-1)/2}(\sum_{a\ge1}2^{-3a/2})^n$, giving (2).
For the last bound use $\sqrt2<99/70$ and $r^3(9-4\cdot99/70)>3$.

## 2. A bound for large predecessors

Write
$$
 I_j=\{y\in V:y<2\cdot3^j\},\quad d_n=L_n-L_{n-1},\quad
 D_n=\sum_{y\in I_{n-1}}d_n(y),\qquad P_n=\exp D_n .
$$
By (1), $P_n$ is the product of $(y-Q_{n-1}(y))/(y-Q_n(y))$
over $I_{n-1}$. For $n\ge2$ choose at most one predecessor $x$
at each $y\in I_n$. Then
$$
 \sum_{\text{chosen }x\notin I_{n-1}}d_n(x)\le 7r^n .             \tag{3}
$$
Indeed the chosen $x$ are distinct and none equals 1. Put
$D=2\cdot3^{n-1}$. For $x\ge D$ we have
$Q_n(x)/x\le3/2^{n+1}\le3/8$ and hence $d_n(x)\le2V_n(x)/x$.
In $[2^kD,2^{k+1}D)$, $k\ge0$, there are at most $3^n$ choices.
Among all odd integers in that interval any one ternary class occurs
at most $1+2^k/3$ times. By Hölder's inequality and (2) the sum in
this interval is at most
$$
 \frac{2}{2^k D}(3^n)^{1/3}\big(3^n(1+2^k/3)\big)^{2/3}
 \frac{r^n}{3}\le (4/3)^{2/3}2^{-k/3} r^n .
$$
Sum the geometric series, using $(4/3)^{2/3}<5/4$ and
$2^{-1/3}<4/5$.

If $d_{n+1}(y)>0$, take the last edge $x\to y$ of a maximizing path.
Then $L_{n+1}(y)=c(x)+L_n(x)$ and $L_n(y)\ge c(x)+L_{n-1}(x)$,
so $d_{n+1}(y)\le d_n(x)$. Distinct endpoints use distinct
predecessors. By (3), $D_{n+1}\le D_n+7r^n$. Since
$$
 256\log\frac{1-r^{n+1}}{1-r^n}\ge256(1-r)r^n>7r^n
$$
by integrating $1/t$ below 1, the rational numbers
$U_n=P_n/(1-r^n)^{256}$ decrease to a limit $P\ge1$.
Also $P_n\to P$.

## 3. Defects and the lower bound

For $F\ge0$ on $V$ tending to zero at infinity set
$$
 E_F(y)=\sup\big(\{0\}\cup\{c(x)+F(x)-F(y):x\in V,\ Sx=y\}\big)
 \qquad(y\in V).
$$
Take one supremum per endpoint. Put $k(x)=\min\{j:x\in I_j\}$.
For $N\ge2$ define $F_N(x)=L_{\max(N-1,k(x))}(x)$. This tends to
zero as $x\to\infty$, by the offset bound and $x\ge2\cdot3^{k(x)-1}$.
We claim
$$
 \sum_{y\in V}E_{F_N}(y)
 \le D_N+\frac{7r^N}{1-r}\le\log U_N .                          \tag{4}
$$
Fix an edge $x\to y$ in $V$. For $k(y)\le N-1$ use
$L_N(y)\ge c(x)+L_{N-1}(x)$ to bound its defect by
$d_N(y)+\sum_{m=N}^{k(x)}d_m(x)$. For $j=k(y)>N-1$ use
$L_j(y)\ge c(x)+L_{j-1}(x)$ to bound it by
$\sum_{m=j}^{k(x)}d_m(x)$. Empty sums are zero. For any finite
list of endpoints choose at most one edge per endpoint. For each
$m\ge N$ all the charges at $x$ have $x\notin I_{m-1}$ and
$y\in I_m$. Apply (3), sum in $m$, then take suprema. The final
bound uses $7/(1-r)<256$ and $-\log(1-r^N)\ge r^N$.

Place $x,y$ in the same component if $S^i x=S^j y$ for some
$i,j\ge0$. Each component has either one cycle or only orbits
tending to infinity, since an orbit with no repetition leaves every
finite set. Write
$$
 \Delta_C=\sum_{x\in C}c(x),\qquad
 A(x)=\sum_{j\ge0}c(S^jx),\qquad A_E=\sup_{x\in E}A(x),
$$
using $A$ only in escaping components $E$. Set
$M=\sum_{C\ne\{1\}}\Delta_C+\sum_E A_E$. On each cycle other than
$\{1\}$, summing defects for any admissible $F$ cancels the
potentials and gives at least $\Delta_C$. On the first $m$ edges of
a ray from $x\in E$ the sum is at least
$\sum_{j<m}c(S^jx)+F(x)-F(S^mx)$. Its endpoints are distinct and
$F(S^mx)\to0$. Take suprema separately in each component and sum.
Consequently
$$
 M\le\inf_F\sum_y E_F(y)\le\log P<\infty                         \tag{5}
$$
by (4). This proves summability before we identify the limit.

## 4. Counting starts by their distinct images

Put $\beta=H_2(3/5)<1$, where $H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$.
For $X=2^h$, $h\ge1$, the positive odd starts in $[X,2X)$ have
$O(X^\beta)$ distinct images under $S^h$.

To prove this, first take $h$ steps under the shortcut map, which
halves an even integer and takes an odd integer to $(3x+1)/2$.
The binary word of departure parities distinguishes residues modulo
$2^h$. Indeed two integers whose difference has valuation $k<h$
have the same parities up to step $k-1$, since each such step
reduces the valuation by one. At step $k$ the parities differ.
Thus the number with more than $3h/5$ odd departures is at most
$2^{\beta h}$, by summing word probabilities under independent
bits with probability $3/5$ of one. Each such word has probability
at least $2^{-\beta h}$.

With $j\le3h/5$ odd departures the shortcut endpoint is at most
$2\cdot3^{3h/5}+(3/2)^h$ by the affine formula. Its odd part equals
$S^j x$. The endpoint together with $j$ therefore determines $S^h x$.
There are $O((h+1)3^{3h/5})=O(X^\beta)$ such pairs, since
$3^3<2^{5\beta}=5^5/(3^3 2^2)$. This proves the count.

Here are three uses of the count. Each gives an $O(R^{\beta-1})$
bound on the sum of costs from starts $x\ge R$ by using
$c(x)\le1/(3X)$ on a shell and summing the shells.

1. On any simple path, count its departures. For a finite path
   discard at most its last $h$ departures in the shell estimate,
   so that the remaining images at odd time $h$ are distinct.
   The discarded cost is at most $h/(3X)$.
2. For $0\le w\le1$, $w(1)=0$ with
   $\sum_{Sx=y}w(x)\le w(y)$ at every $y$ including 1, count starts
   with weight $w$. Iteration bounds the weight at any one image
   at odd time $h$ by 1.
3. For each $y\in I_{n-1}$ with $d_n(y)>0$ choose the start $x$
   of a maximizing path of length $n$. Deleting the first step
   shows $d_n(y)\le c(x)$. The starts have distinct images under
   $S^n$. For $n\ge h$ this implies distinct images under $S^h$.
   For $n<h$ there are at most $3^{n-1}\le3^{3h/5}$ endpoints if
   $n\le3h/5$. In the remaining case $3h/5<n<h$, the images
   under $S^n$ need a separate count. For the starts with at most
   $3h/5$ odd departures in the shortcut word, use the same pair
   as above, now taking $n-j$ further odd steps. The other starts
   already number at most $2^{\beta h}$.

In the third application the tail bound is uniform in $n$.

## 5. Counting a component once

Restrict the chosen starts in the third application to $x<R$.
There are only finitely many. Those reaching 1 eventually contribute
nothing. Those reaching a cycle $C\ne\{1\}$ eventually contribute
at most $\Delta_C$ in total. Indeed for every $y\in C$ and all
large $n$, the maximizing last edge comes from the cycle predecessor
$z$. A path arriving through another predecessor has distinct
departures, hence bounded cost by section 4. Following the cycle
gives unbounded cost with the budget. Thus
$L_n(y)=c(z)+L_{n-1}(z)$ on the cycle, and
$\sum_{y\in C}d_n(y)=\Delta_C$.

In an escaping component $E$ the finitely many possible starts
eventually run along a common ray, with fixed time shifts. At a
chosen endpoint $y=S^n x$ the increment $d_n(y)$ is the length of
the interval
$$
 \big(L_{n-1}(y)+A(y),\ A(x)\big]\ \subseteq\ [0,A_E] .           \tag{6}
$$
Indeed $L_n(y)=A(x)-A(y)$. For all large $n$ the intervals from
these starts are disjoint. To see this, suppose $y'=S^n x'=S^i y$
is later on the common ray, $i>0$. Both endpoints are beyond the
common entry point, so the path from $x'$ reached $y$ at time $n-i$.
Thus $A(x')\le L_{n-1}(y)+A(y)$. This proves disjointness even
when the paths first enter the ray at different times.

Taking the upper limit gives $\limsup_n D_n\le M+O(R^{\beta-1})$.
Letting $R$ tend to infinity in (5) and this bound gives
$$
 \log P=M=\inf_F\sum_y E_F(y).                                  \tag{7}
$$
Every component other than the basin of 1 contributes positively.
This proves the criterion for convergence, since removing initial
powers of two reduces ordinary positive starts to odd starts.

## 6. Maximizing the cost of a selection

Use the weights of section 4, item 2. Boolean weights are exactly
the indicators of sets $K\subseteq V$ with $S(K)\subseteq K$ and
$S$ injective on $K$. Both weight spaces are compact in the product
topology, since each incoming inequality is the conjunction of all
its finite partial sum inequalities. The uniform tail bound makes
$w\mapsto\sum_x w(x)c(x)$ continuous. Both maxima exist.

Weights on a cycle must be constant by the incoming inequalities.
This leaves no weight for any other predecessor, hence none for
any feeder. The cycle at 1 has weight zero. In an escaping component
a finite set of pairwise incomparable vertices has total weight at
most one. Here two vertices are comparable when one reaches the
other. Trace the finitely many paths to a common later vertex.
At each merger the outgoing weight dominates the sum arriving
from different branches, and no starting vertex lies on another
starting path. The same argument bounds the total by $w(y)$ if
they all reach $y$.

For a finite list of distinct vertices in $E$, join each to the
first strictly later listed vertex it reaches, if any. In this
finite forest the incoming neighbors of each vertex are incomparable,
as are the roots, which have no successor on the list. The weight at
each vertex dominates the incoming sum in the forest. Start the
excess there and pass it along the chain to its root. This decomposes
the weights on the list as a nonnegative sum of chain indicators
with coefficients totaling the sum of the root weights, at most one.
Each chain costs at most $A_E$. Exhaust the component by finite lists
to bound its weighted sum by $A_E$.

Conversely one can select the whole of each nontrivial cycle and
one forward ray in each of finitely many escaping components, with
cost in each arbitrarily close to $A_E$. By (7) both maxima are
$\log P$. In any maximizing Boolean support every nontrivial cycle
occurs and each escaping component contributes exactly $A_E$. Its
selected vertices form one chain. Two incomparable ones would give
two selected predecessors at their first merger. The chain can have
a first vertex or extend infinitely backwards. This argument does
not require $A_E$ to be attained by a ray from a single start.

## 7. Attaining the minimum

Fix a maximizing Boolean support $K$. For $y\in V\setminus K$ let
$F(y)$ be the supremum of costs of finite paths ending there. These
paths are simple and wholly outside $K\cup\{1\}$. Thus $F$ is finite
by section 4, and the defect is zero at each such $y$. For $y\in K$
write
$$
 t(y)=\sup\big(\{0\}\cup\{F(x)+c(x):x\in V\setminus K,\ Sx=y\}\big).
$$
Both these $F$ and $t$ values tend to zero globally at infinity.
Indeed any contributing path of cost greater than $\epsilon>0$
uses a bounded departure by section 4. From each bounded departure
only finitely many endpoints occur through the first visit to
$K\cup\{1\}$. Such a visit follows from the component description in
section 6.

On each selected cycle set $F$ constant at the largest $t$ there.
The defects on the cycle sum to its cost. These constants tend to
zero across cycles, and each cycle is finite.

On a selected escaping chain $(x_i)$ indexed in forward order by
the nonnegative integers or by all integers put
$$
 T_i=\sum_{j<i}c(x_j),\qquad t_i=t(x_i),\qquad
 F(x_i)=\min\left(T_i,\ \sup_{j>i}t_j\right).
$$
We have $t_i\le T_i$. A more costly incoming path followed by the
ray from $x_i$ would exceed $A_E$. In particular at a first vertex
both $t_i$ and $F(x_i)$ vanish. The function tends to zero at the
forward end by decay of $t$, and at an infinite backward end by
summability. Across chains use $0\le F(x_i)\le A_E$ and
$\sum_E A_E<\infty$. Thus the completed function is admissible.

Now $F(x_i)+c(x_i)$ dominates both $t_{i+1}$ and $F(x_{i+1})$.
If $F(x_i)=T_i$ use $T_{i+1}=T_i+c(x_i)$. Otherwise use the tail
supremum. Hence the defect at $x_{i+1}$ equals
$F(x_i)+c(x_i)-F(x_{i+1})$. Summing along the chain gives $A_E$,
since the endpoint potentials vanish. This attains (7).

## 8. One time for all prescribed lags

Let $X=2^b$ for an integer $b\ge1$. Given $p=\lfloor XP\rfloor/X$,
search for $N\ge2$ with
$$
 2^N\ge16 X^2,\qquad U_N<p+1/X,\qquad B=3^{N-1} .
$$
Here $B$ denotes the resulting time. This rational search ends
since $U_N\downarrow P<p+1/X$. For every maximizing Boolean support
$K$ the defects of $F_N$ on $K$ alone sum to at least $\log P$.
Indeed sum along the cycles and selected chains as in section 3.
At a finite start the initial potential is nonnegative, and at any
infinite end the potential tends to zero. By (4),
$$
 \sum_{y\in V\setminus K} E_{F_N}(y)
 \le\log(U_N/P)< f(X),\qquad f(x)=\log(1+1/x),                   \tag{8}
$$
since $p\le P$ and $P\ge1$.

Take any odd $x\le X$, so $x\le X-1<B$. If its orbit first crosses
to $y\ge B$, the path through that crossing is simple and $y<2B$
by $Sz\le(3z+1)/2$. There $F_N(y)=L_{N-1}(y)\le2^{2-N}$ since
$Q_{N-1}(y)/y\le2^{1-N}$. For a departure $z$ with gap $a$,
$$
 c(z)+f(Sz)=\log\frac{3z+1+2^a}{3z}\ge f(z).
$$
If $y\notin K$ the path avoids $K\cup\{1\}$ by forward invariance.
Its defects sum to at least $f(X-1)-f(y)-F_N(y)$ by telescoping.
But
$$
 f(X-1)-f(X)=-\log(1-X^{-2})>X^{-2},\qquad
 f(y)+F_N(y)\le3^{1-N}+2^{2-N}<X^{-2}.
$$
This contradicts (8). Thus a first crossing enters $K$ if the path
has not already entered it. The crossing occurs by time $B$ whenever
it occurs, by simplicity below $B$. Without a crossing the orbit
reaches a cycle by then. Consequently $S^B x\in K\cup\{1\}$ for every
such start. If the orbit of such a start ever repeats, it has reached
its cycle by then, since a selected vertex in a periodic component
is on the cycle.

The map on $K\cup\{1\}$ is injective. For any odd $x,y\le X$ and
any specified integer $d\ge0$ we obtain
$$
 (\exists j\ge0:\ S^{j+d}x=S^j y)
 \quad\Longleftrightarrow\quad S^{B+d}x=S^B y .
$$
An earlier equality propagates forwards and a later one pulls back
by injectivity. No identification of $K$ is needed. This supplies
neither the digits of $P$ nor a bound on an unknown lag.
