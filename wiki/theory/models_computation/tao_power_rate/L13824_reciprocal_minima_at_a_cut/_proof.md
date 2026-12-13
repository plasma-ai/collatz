---
name: theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof
desc: |
  On a shell of integers, long paths within the cut
  have few labels. Short exits can be summed over
  inverse words, with a geometric estimate for the
  cost of truncation.
tags: []
sources: []
created: 2026-12-13T06:32:11Z
updated: 2026-12-13T06:32:11Z
---

# theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof

[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_index|..]]

***

Use the notation of the statement. Work first with the
ordinary shortcut map.

## The cost of long paths before the first exit

Call a component open if it has an edge leaving the interval.
Each open component has exactly one such edge. Its tail is
an odd integer $z\le Y$ with $3z+1>2Y$. All its sites have the
same last site $z$ before their first exit. Each other
component contains one cycle. These facts follow by following
successors until exit or repetition. The resulting label is
constant across every retained edge.

Use dyadic shells $M=2^l\le x<2M$ and truncate them at $Y$.
Call $x$ late if it is still in the graph through date $l$,
meaning that no earlier or current date exceeds $Y$.
All late sites on this shell occupy at most $O(M^{1-d})$
components for an absolute $d>0$. Indeed their labels are
also the labels of $T^l x$. On the whole shell the $l$
parities run through all words exactly once by binary lifting.
Indeed two lifts differing by $2^i$ after fixing $i$
parities give states at time $i$ differing by a power
of three, hence by an odd number. Thus exactly one lift gives each next bit.
For any fixed $a>1/2$, the fraction with at least $aj$
ones in the first $j\le l$ positions is at most
$((1+e^t)e^{-at}/2)^j$ for any $t>0$ by summing exponential
weights. The base is below one for sufficiently small $t$
by its derivative at zero. Hence only $O(M^{1-d_1})$
words have more than $.55l$ ones for some $d_1>0$. With $q$ ones the affine formula gives
$$
              T^l x\le 2\cdot 3^q+(3/2)^q .
$$
For instance, the additive contribution from the $q$ odd
steps is greatest with the odd steps last. Use
$.55\log_2 3<1$. This proves the assertion, also when
$Y=\infty$. By Hölder, for any subset of the late sites
the sum of their norms grouped by component is
$$
 \ll_s M^{-1} M^{(1-d)(1-1/s)} M^{1/s}
          = M^{-d(1-1/s)}.                                    \tag{4}
$$
Use $1/s=0$ at infinity. This already proves finiteness
for the full partition.

Take $K=\lfloor Y^{1/4}\rfloor$, $m=\lfloor(\log_2 Y)/100\rfloor$.
By (4) the late sites $x>K$ can be dropped with power error
using the triangle inequality. Of the sites which exit
at some $j\le l$, those with $j>m$ have total reciprocal
mass $O(Y^{-c})$ for some $c>0$. To see this, a first
exit at $j$ implies at least $.55j$ ones for all sufficiently
large $j$. Otherwise
$$
                T^j x\le 2^{-.12j}x+ (3/2)^{.55j}\le Y
$$
for large $Y$, since $j\le l\le\log_2 Y$ and
$1-.55\log_2 3>.12$. On a whole shell with $l\ge j$ the
bad fraction is exponentially small in $j$. Sum over $j>m$
and the $O(\ln Y)$ shells.

There remain $x\le K$ and all sites exiting by time $m$.
These sets are disjoint, since $T^j x+1\le(3/2)^j(x+1)$.
Every short exit has $x\gg Y(2/3)^m$. In each component
there are at most $2^m$ short exits, by counting inverse
paths of lengths $0,\ldots,m-1$ to the last site. Counting
the two sets separately in the sum of norms costs at most
$O(K3^m/Y)$, using the sum of short weights on at most
$K$ intersecting components. This too is power small.

## The constant from short exits

Index an inverse word $w$ of length $j$ from its last site
$z$, successively using $v\mapsto2v$ or $v\mapsto(2v-1)/3$.
The second requires $v\equiv2\bmod3$. Write $q_i$ for the
number of these second choices through step $i$ and put
$A_i=3^{q_i}/2^i$, $A_0=1$. The word is admissible on one
class modulo $3^{q_j}$. At each step requiring a residue,
the values on the old class progress by a power of two.
Exactly one of the three lifts therefore works.
This statement applies to positive integers and to a
uniform ternary integer $Z$ (independent uniform trits).
On positive integers all legal inverse steps stay positive.
For $2/3\le u\le1$, form the vector indexed by all words,
including the empty word, with entries
$$
         V_w(u,Z)=A_j[Z\text{ admits }w]
                              [u\le\min_{0\le i\le j} A_i].
$$
The constant in (1) is
$$
             B_s=\tfrac12\int_{2/3}^1
                  \mathbb E\|V(u,Z)\|_{\ell^s}\,\frac{du}{u}.    \tag{5}
$$
For $1<p<\min(s,2)$ the expected sum of the $p$th powers at
level $j$ is bounded by
$$
        \left(2^{-p}+(3/2)^p/3\right)^j=\mu_p^j,\qquad \mu_p<1,
$$
by strict convexity between the two values one at $p=1,2$.
The tail from level $m$ costs at most
$\tfrac12\ln(3/2)(\mu_p^m/(1-\mu_p))^{1/p}$ by Jensen.
Thus the constant has an effective geometric approximation
by finite sums of integrals of step functions against $du/u$.
Given $1/s$, search for a rational $1<p<2$ with
$1/p>1/s$ to make this tail estimate effective. On a
finite list of length $N$, the norm lies between the
maximum and $N^{1/s}$ times that maximum. This permits
approximation even when $1/s$ is arbitrarily close to
zero, including zero itself. The empty word gives strict
positivity. On $Z\equiv2\bmod3$ the first odd inverse
also contributes throughout the interval. Hence $B_s$
is strictly decreasing in $s$ by strict comparison of
the norms there.

The actual inverse prefix at step $i$ has value
$(z-P_i)/A_i$ with $0\le P_i\le(3/2)^i$.
Indeed $P_0=0$, a doubling leaves $P_i$ unchanged and the
other choice adds $A_{i-1}/2$ at step $i$. The cutoff condition
is $z\le YA_i+P_i$. For each word of length below $m$,
replacing every cutoff by $z\le YA_i$ changes membership
at only $O(1+(3/2)^m)$ integers, by taking minima.
At $z\gg Y$ each reciprocal is $O((3/2)^m/Y)$, and
replacing $A_j/(z-P_j)$ by $A_j/z$ costs $O((3/2)^{2m}/Y^2)$.
Sum these errors over words and sites. The cost is
$O(2^m(3/2)^{2m}/Y)$ by the triangle inequality. The lower
endpoint $z>(2Y-1)/3$ may be moved to $2Y/3$ within this
bound. Inverse paths retained by the cut enumerate the
sites exactly once since each exits and has a unique
forward path to $z$.

Finally the vector truncated to $j<m$ reads only the residue
of $z$ modulo $3^m$. On each class of odd $z$ modulo
$2\cdot3^m$, its norm divided by $u=z/Y$ is nonincreasing
in $u$ and bounded by $O(3^m)$. After the factor $1/Y$,
summing over the class differs from the integral with
factor $1/(2\cdot3^m)$ by $O(3^m/Y)$ using monotonicity.
Summing the errors costs $O(9^m/Y)$. Together with the
tail bound this proves (1).

## Passage to the limit and the rate

For any fixed $L$, connectivity on $[1,L]$ stabilizes at
the full partition as $Y\to\infty$, since each connected
pair has a finite path. For $x\le K$, $j\le\log_2 x$ implies
$T^j x+1\le(x+1)(3/2)^j<Y$ for large $Y$. Thus (4) lets
us discard $L<x\le K$ at cost $O_s(L^{-d(1-1/s)})$, both
in the cut and in the full graph. This proves (2).

All starts reach one if and only if the full partition
has just one component. In fact two vertices whose forward
paths meet share a component, and meeting is transitive
and holds along each edge. Apply this to the cycle of
one. Since each other component makes a strictly positive
contribution, (2) gives the equivalence in (3).

At $s=\infty$, $U_s(Y,K)$ is one plus a nonnegative sum,
one reciprocal per component meeting the initial segment
and disjoint from the component of one. If the asserted
power upper bound holds, (1) makes this sum $O(Y^{-b'})$
for some $b'>0$. Every $x\le\min(K,Y^{b'/2})$ must then
be in the component of one for large $Y$. This means an
actual visit within the cutoff. Choosing $Y$ polynomial
in $x$ proves the uniform height bound. Conversely a
polynomial height bound puts every input through $Y^\alpha$
in the component of one for some $0<\alpha<1/4$ and all
large $Y$. Drop the rest of the initial segment by (4)
and apply (1).

## Fixed finite changes

Let $F$ agree with $T$ off a fixed finite set. At every
time $j$,
$$
             F^j x+1\le C(3/2)^j(x+1)
$$
for a fixed $C$. If a change was used, apply the ordinary
bound starting just after the last such use, when the site
is bounded. Otherwise the ordinary estimate applies from
time zero. From a changed site both maps stay below $Y$
for the next $\lfloor\log_2 Y\rfloor$ steps for large $Y$,
by $\log_2(3/2)<1$. Hence all exits by that time are
identical, including their paths to the last site.
Their grouping by last site is unchanged. For late
sites visiting a changed site through time $l$, only a
fixed number of further labels are needed in (4). All
others still use the original bound on $T^l x$. This
applies also in the full graph. The short exit calculation
and the initial segment argument now give (1) and (2)
for $F$.
