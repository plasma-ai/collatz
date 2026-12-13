---
name: theory/models_computation/tao_power_rate/L13852_two_positive_sparse_residues/_proof
desc: |
  Classify sparse representatives by carrying.
  Use positivity backwards and estimate the loss
  on repeated displacements. A finite iteration
  controls strict records. Merging all intervals
  of precision bounds logarithmic density.
tags: []
sources: []
created: 2026-12-13T20:04:57Z
updated: 2026-12-13T20:04:57Z
---

# theory/models_computation/tao_power_rate/L13852_two_positive_sparse_residues/_proof

[[theory/models_computation/tao_power_rate/L13852_two_positive_sparse_residues/_index|..]]

***

Use the notation of the statement, and put
$H_i=\log(x_i+1)$. The arithmetic inputs are the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
and its application to
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|distinct displacements]].

## 1. Classifying the two residues

The bound $2^{A_i}x_i\le4^iz$ gives
$i\le A_i\le2i+\log z$. Let $w,v$ be sums as in
the statement representing $P_i,P_{i+1}$. Since
$P_{i+1}=3P_i+2^{A_i}$, for all sufficiently large
$N$ we have an equality of integers
$$
                         3w+2^{A_i}=v .                        \tag{4}
$$
Indeed, otherwise take a sequence of nonzero
differences of valuation at three at least $t$.
Fix the numbers of summands, and use their powers of
two, including $2^{A_i}$, as an integer vector of
maximum norm at most $2^{O(N)}$. Restrict to a rational
subspace of least dimension containing infinitely many
vectors. On this subsequence project to a coordinate
basis there. At infinity and two use the coordinates
of the projection. Their absolute values multiply to
one over these two places. At three take the nonzero
difference form completed to a basis by coordinates.
These forms are fixed and rational, and their product
in absolute value at three is at most $3^{-t}$. One
may divide the projected vector by its common power
of two. This preserves the three-place product, gives
a primitive vector and cannot increase the norm. The
Subspace Theorem gives a proper rational subspace
containing infinitely many projected points, contrary
to minimality. In dimension one use the product formula.

Put $u=w/2^{A_i}$. Both $u$ and $3u+1$ have at
most two ones in their finite binary expansions,
including positions below zero. For $u=2^a$ the
ones of $3u$ are at $a,a+1$, forcing $a=0,-1$.
For $u=2^a+2^{a+1}$ they are at $a,a+3$, forcing
$a=0,-3$. These latter values of $u$ are $3,3/8$
and cannot be congruent to $x_i$ at three since
$i\ge1$. For $u=2^a+2^b$ with $b\ge a+2$ the
four ones of $3u$ occupy $a,a+1,b,b+1$. Adding one
must carry through at least three ones starting at
zero. Hence $b=a+2$ and $a=0,-1$.

This gives precisely $u\in Y$. Also $x_i\equiv u$
modulo $3^t$ since $i\ge t$. Conversely for $y$ in
(2) take $w=2^{A_i}y$, $v=2^{A_i}(3y+1)$.
The exponents are in range by the bounds on $A_i$.
Thus (2) is equivalent to the pair test for all
sufficiently large $N$, uniformly over its dates.

## 2. A match controls the preceding heights

At any date with $p_i$ large choose a maximizing
$y_i$. We have $x_i>y_i$ as $2(x_i-y_i)$ is a
nonzero multiple of $3^{p_i}$. In particular
$$
 \theta p_i\le H_i+O(1)\le qi+O_z(1),
$$
using $x_{h+1}+1\le(3/2)(x_h+1)$. Thus $s_i=i-p_i$
is positive for late dates. Put $u_i=y_i$ and invert
the actual gaps through this interval:
$$
           u_h=(2^{g_h}u_{h+1}-1)/3,\qquad s_i\le h<i .
$$
We have $v_3(x_h-u_h)=h-s_i$. The first numerator
is integral since $2y_i$ is. The valuation gives
divisibility by three at each step. The first
inverse is nonnegative. If it were zero then the
next would be $-1/3$, impossible for $p_i\ge2$.
All earlier terms are positive integers and from
the second inverse onwards they are odd.

The actual path is larger throughout. With positive
affine maps of positive intercept acting on both,
$x_h/u_h$ decreases with $h$. Since $u_i\le5$,
$$
           H_i\le\min_{s_i\le h\le i}H_h+O(1).                \tag{5}
$$
The same argument works up to any intermediate
comparison value bounded above by five.

Take strict records of $p_i$ starting with the
first positive one. Fix the choice of $y_i$ once
at each record. For record $i$ let $a$ be the
first record having the same displacement
$2^{A_i}3^{-i}(x_i-y_i)$. Write $\ell=i-a$. Then
$p_a=p_i-\ell$ by the trit valuation, and $u_a=y_a$
by the affine identity. If $\ell>0$, $u_a$ is
integral, so it is one or five. All steps from
$a$ up to the last two follow actual odd returns
of the comparison value, since both ends are odd.
Five goes to one and all subsequent ordinary gaps
are two. At most two terminal gaps remain and
they too are bounded, since the input there is
bounded and every output is at least $1/2$.
On gaps two, $x_{h+1}-1=(3/4)(x_h-1)$, so
$$
            H_i-H_a=-(2-\theta)\ell+O(1).                     \tag{6}
$$
Indeed the first and last boundedly many exceptional
steps change the log by $O(1)$ and the large final
site excludes one on the whole path for late records.

Here $s_a=s_i$, and the same positive inverse chain
stopped at $a$ gives (5) on $[s_i,a]$. Thus for
$0\le b<a$, combining both uses of (5) with (6) yields
$$
 H_i-\min_{b\le h\le i}H_h
        \le \big(q(i-b-p_i)-(2-\theta)\ell\big)_++O(1).       \tag{7}
$$
For $h\ge s_i$ apply (5). For $h<s_i$ bound growth
from $h$ to $s_i$ by $q(s_i-h)$, then use the
comparison up to $a$ and the drop to $i$.

## 3. Finite lists of records

Suppose (1) fails. Choose $\epsilon>\tau/4$ with
$M_N\ge\epsilon N$ eventually. Put
$$
      K=1/\epsilon,\qquad L=\theta/q,\qquad
      c=(2-\theta)/q=L-2.
$$
In particular $K<4(L+1)$ and $2/3<c<1$.
From a late record $i$ take as predecessor the last
record $b$ strictly before the first occurrence $a$
above. Since $H_a\ge H_i-O(1)$ and $p_i\ge\epsilon i$,
we have $a\gg i$. Hence $p_b\ge\epsilon(a-1)$ and
$b\gg i$ too.

Fix $m$ and take $m$ such steps backwards from
arbitrarily late records. Write the resulting list
in increasing order $i_0,\ldots,i_m$, abbreviating
the precisions and repeat lengths by $p_j,\ell_j$
with **list** subscripts in this section. Its
displacements are pairwise distinct by construction.
All dates and precisions are comparable to the
last date with constants allowed to depend on $m$.
Apply [[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
at three to every initial part of the list, with
scale $i_m$ and denominators at most two. Use
$H_{i_0}\le qi_0+O_z(1)$ and (7) on successive pairs.

Divide dates, precisions and repeat lengths by $p_0$
and take a subsequential limit for this fixed $m$.
Reuse the notation for the limits. Then $1=p_0\le
p_1\le\cdots\le p_m$, and for $j\ge1$ with
$d_j=i_j-i_{j-1}$,
$$
 0\le\ell_j\le p_j,\qquad d_j\ge\ell_j,\qquad
 i_j\le Kp_{j-1}+\ell_j .
$$
The last inequality uses $p_b\ge\epsilon(a-1)$
before normalization. The initial part estimates
give nonnegative quantities for $0\le j\le m$:
$$
 T_j=i_0+\sum_{h=1}^j(d_h-p_h-c\ell_h)_+
                         -L\sum_{h=0}^j p_h\ge0.              \tag{8}
$$

## 4. Bounding the length of such lists

Set $B_j=i_j-T_j$ and $o_j=(p_j+c\ell_j-d_j)_+$
for $j\ge1$, with $B_0=Lp_0$. We have
$$
 \begin{aligned}
 B_j&=B_{j-1}+(L+1)p_j+c\ell_j-o_j,\\
 0&\le o_j\le p_j,\qquad Lo_j\le T_{j-1},\\
 B_j+T_j&\le Kp_{j-1}+\ell_j .
 \end{aligned}
$$
Indeed $c<1$, and when $o_j>0$ the rise in (8)
is zero, giving $T_{j-1}=T_j+Lp_j$.

Starting with $R=s=0$, propagate a lower bound
$B_{j-1}\ge R p_{j-1}+s T_{j-1}$. Put $u=R/K$,
first reducing $R$ to $K$ if larger. We obtain
$$
 \begin{aligned}
 B_j&\ge R p_{j-1}+(L+\min(1,Ls))p_j+c\ell_j,\\
 (1-u)B_j&\ge
       \big(L+\min(1,Ls)-(u-c)_+\big)p_j+uT_j .
 \end{aligned}
$$
Here the second line eliminates $p_{j-1}$ and
uses $\ell_j\le p_j$. It is impossible at $u=1$.
For $u<1$ the next constants are
$$
 R'=\frac{L+\min(1,Ls)-(u-c)_+}{1-u},
 \qquad s'=\frac{u}{1-u}.
$$

These updates are nondecreasing in each variable,
also above $u=c$ since $L+c>1$. The iterates thus
increase weakly. If $R$ stays below $K$, its limit
has $u<1$ since the numerator stays bounded below
by a positive constant. At this limit
$$
 K u(1-u)=L+\min(1,Lu/(1-u))-(u-c)_+ .
$$
For $u\le1/(L+1)$ we would have $Ku(1-u)^2=L$,
impossible since $4K/27<16(L+1)/27<L$. For larger
$u$, using $K<4(L+1)$ gives
$$
                (L+1)(2u-1)^2<(u-c)_+ .
$$
The right side is zero for $u\le c$. For $u>c$
it is below $1/3$ while the left side exceeds
$(L+1)/9>1/3$. Thus $R$ reaches $K$ or higher
after finitely many steps. Choosing $m$ one larger
than this number contradicts (8). This proves (1).

## 5. The union of the tested intervals

Suppose $z$ misses one. No exact equality with $Y$
is possible, as the only odd integers there both
reach one. Use all sufficiently large $i$ satisfying
$p_i\ge\alpha i$ and associate $(s_i,i]$ to each.
By (2) every sufficiently large successful $N$ has
such an $i<N$ with $p_i\ge\alpha N$.

Let $U(n)$ be the union of intervals ending through
$n$. We claim
$$
                         |U(n)|\le\tau n+o(n).                 \tag{9}
$$
First restrict to $i\ge\delta n$ for fixed
$0<\delta<1$. Choose a minimal subcover of this
restricted union $U$. Ordered by right endpoint,
the left endpoints increase strictly, since no
interval can contain another. No three intervals
have common intersection since the outer two
would cover the middle one. Their lengths are at
least $\alpha\delta n$, so at most $2/(\alpha\delta)$
intervals remain. The displacements are distinct
as their valuations at three are $-s_i$.

Use L13851 on this bounded list if nonempty.
At the first date $i$ use $H_i\le q s_i+O_z(1)$
by (5). At each later $i$ with preceding date $b$
the rise costs at most $q(s_i-b)_++O(1)$, again
by (5) and the upper bound on growth. Thus
$$
 \theta |U|\le\theta\sum p_i
                 \le q(n-|U|)+o_\delta(n)
$$
with sum over the retained dates. Indeed the
intervals between successive endpoints contribute
only their uncovered lengths. Omitted early dates
add at most $\delta n$ to the union. Let $\delta$
decrease to zero to obtain (9).

## 6. Logarithmic density

In the infinite union merge overlapping or touching
intervals. Each resulting component is bounded:
otherwise from some fixed endpoint we could extend
a covered interval to arbitrarily large right
endpoints $n$, using only intervals ending by $n$,
contrary to (9). The left endpoints tend to infinity
since $p_i\le qi/\theta+O_z(1)$, so this extension
can be done in order of increasing right endpoint.
Finitely many components give only finitely many
successful horizons.

Write the components in order as $(s_j,n_j]$,
now with component subscripts. Put $l_j=n_j-s_j$,
$S_j=\sum_{a\le j}l_a$. By (9), for any $\tau<T<1$
eventually $S_j\le T n_j$. If a date $i$ in this
component witnesses success at $N$, then
$\alpha N\le p_i\le i-s_j$ and $p_i\le l_j$.
Since $i<N$, this requires
$$
                    s_j/(1-\alpha)<N\le l_j/\alpha.
$$
Thus the reciprocal sum from this component is at most
$$
       \left[\ln\frac{(1-\alpha)l_j}{\alpha s_j}\right]_+
                          +O(1/s_j).
$$
Among nonempty ranges, $s_j$ grows at least geometrically
since $l_j>\alpha s_j/(1-\alpha)$. The errors are summable.

Put $u_j=l_j/S_j$ for $j>1$. Then
$s_j\ge S_j(1/T-u_j)$ eventually. The main term is
at most the numerator in (3) with $T,u_j$ in place
of $\tau,u$. Bound it by the corresponding supremum
times $-\ln(1-u_j)=\ln(S_j/S_{j-1})$. Summing
telescopes. Only $s_j<X$ matter through $X$, and
these have $n_j\le X/(1-T)$ apart from finitely
many early components. Divide by $\ln X$ and take
the upper limit. Finally let $T$ decrease to $\tau$.
The quotient in (3) extends by zero at both endpoints
continuously and uniformly for $T$ near $\tau$.
This proves (3).

## 7. Thresholds

For $\alpha=\tau$ the numerator in (3) vanishes.
For $\alpha=1/4$ use $\tau<27/100$ from $3^{46}<2^{73}$.
It suffices to have
$$
        (1-u)\left(\frac{81u}{100-27u}\right)^{50}<1
                          \qquad(0<u<1).
$$
Its maximum occurs where $50(1-u)=u(1-27u/100)$,
between $9855/10000$ and $9856/10000$ by substitution.
There the inequality follows from
$$
  145(81\cdot9856)^{50}
                  <10000(1000000-27\cdot9856)^{50}.
$$
By continuity at both endpoints the supremum in (3)
is strictly below $1/50$. Hence both density tests
exclude a miss. For $\alpha>\tau/4$ equation (1)
gives arbitrarily large $N$ with $M_N<\alpha N$.
On a miss these horizons cannot succeed. Conversely
on reaching one, take $i=N-1$ in (2) for every
sufficiently large $N$. This proves all assertions.
