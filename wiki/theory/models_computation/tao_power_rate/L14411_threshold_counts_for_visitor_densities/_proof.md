---
name: theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof
desc: |
  Cover each marked set by finitely many forward paths.
  Count vertices and edges after the last merger. A second
  forest ends at the first tilted minima and bounds the
  overlap. Runs of these minima force absolute error on escape.
tags: []
sources: []
created: 2026-12-23T03:02:06Z
updated: 2026-12-23T03:02:06Z
---

# theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof

***

Use the [[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|notation of L14411]].
We first establish the counting identities and the lower bound
for any fixed rational $0<\tau\le\sigma=1/128$. Only the final
comparison needs the strengthened descent estimate.
Write $\theta=\log_2 3$.

## Splitting the visits

For $s=\tau,\sigma$ let $d_s(x)$ be the earliest minimizing
date of $2^{si}T^i x$, $P_s(x)=T^{d_s(x)}x$ and
$H_s=\{x:d_s(x)=0\}$. Omit the subscript at $\tau$.
Positivity gives $d_s(x)\le(\log_2 x)/s$. An even departure
lowers the tilted value, so every member of $H_s$ is odd.
Call these sites heads at tilt $s$.

Restriction to any suffix beginning at or before the minimum
preserves the minimizing date relative to the original start.
Thus $d_s$ is first entrance to $H_s$. We have
$H\subseteq H_\sigma$ and $P(x)=P(P_\sigma(x))$. No site
repeats through the stop inclusive. A repeat at $i<j\le d(x)$
would give the same stopping site $j-i$ dates earlier with
strictly smaller tilted value.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the law of $P_\sigma(x)$ for uniform $1\le x\le X$ tends
in total variation to a probability $\mu$ with
$\mu_u\ll1/u$. Its image $\pi$ under $P$ is the limiting
law of the stopping site. Both probabilities give each
component $C$ its natural density $\rho_C$. In particular
these densities sum to one. Every component contains a site
prime to three, by following the path through an odd departure.
Its visitors have positive density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]],
so $\rho_C>0$.

For fixed $y$, the first site in $\{y\}\cup H_\sigma$ has a
limiting law in total variation by
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
with singleton target. Neither a visit to $y$ nor the stop
could precede that site. Continuing from it determines all
three visitor events, giving $\lambda_y,R_y,V_y$. In particular
$$
 V_y=\sum_{z\in H:\ T^j z=y\text{ for some }j\ge0}\pi_z.
$$
The event counted by $R_y$ also forces $P(x)=P(y)$, so
$R_y\le\pi_{P(y)}$. We have
$$
 \lambda_y=
 \begin{cases}
 R_y+V_y & \text{if }y\text{ is nonperiodic},\\
 V_y & \text{if }y\text{ is periodic},
 \end{cases}
 \qquad
 \sum_{Tu=y}R_u=R_y+\pi_y .                                    \tag{5}
$$
Indeed a nonperiodic site can occur only once. A periodic
site seen before the stop recurs afterwards. A visit up to
and including the stop has exactly one preceding edge unless
the path starts at $y$, an event of density zero. The absence
of repeats through the stop makes the edge count disjoint.

## Sites visited before the stop

We prove that for some $\epsilon>0$, uniformly in $y$ and $X$,
$$
 \frac{1}{X}\#\{1\le x\le X:T^i x=y\text{ for some }0\le i<d(x)\}
       \ll_\tau y^{-\epsilon}2^{-\epsilon d(y)}.                \tag{6}
$$
We use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
at zero digit depths. For odd $u$, count paths reaching $u$
with tilted value at $\sigma$ strictly below every earlier
value. There are $O(X/u)$ odd starts through $X$ uniformly.
For $1\le X/u$ bounded, enlarge $X$ to a fixed sufficiently
large multiple of $u$. There are none for $X<u$. Removing
initial halvings preserves strictness, so summation at the
cutoffs $X/2^a$, $a\ge0$, includes even starts at bounded cost.

We record the parity count used twice below. Write $J_k(u)$
for the odd departures in $k$ steps. If $u\ge2^k$ and
$T^k u\ge2^{-\sigma k}u$, then
$$
 T^k u\le 3^{J_k(u)}(2^{-k}u+1)
       \le 2\cdot 3^{J_k(u)}2^{-k}u,\qquad
 \theta J_k(u)\ge(1-\sigma)k-1 .
$$
The affine bound sums the added terms, at distance $i$
from the end bounded by $2^{-i}3^{J_k(u)}$ for $1\le i\le k$.
Since $(1-\sigma)/\theta>1/2$, the binomial tail gives
$O(2^{(1-\delta)k})$ parity words for an absolute
$0<\delta<1$. Each word fixes one class modulo $2^k$.
Adding $2^i$ to the input preserves the previous $i$ parities
and increases the site at date $i$ by the odd integer
$3^{J_i(u)}$, flipping that parity.

Suppose $y$ is odd. On each counted path take the earliest
$\sigma$ minimum through the visit to $y$. Its site $u$ is
odd, since the endpoint is odd and every even departure
decreases the tilted value. Let $\ell$ be the distance from
$u$ to $y$. This prefix is a strict arrival at $u$. The
remaining time from $u$ to the $\tau$ stop is $\ell+d(y)>0$,
so
$$
 u>2^{\tau(\ell+d(y))}P(y),\qquad y\le2^\ell u .
$$
Thus $u\ge\max(y^{\tau/(1+\tau)},2^{\tau d(y)})$.

For $2^m\le u<2^{m+1}$ take $k=\min(m,\ell)$. The
parity count applies since the tilted value at the cut
is minimal through $y$. For $k<m$ the word inverts from
$y$ to at most one $u$. For $k=m$ there is at most one
$u$ in the octave per word, counting this $u$ just once
over all $\ell\ge m$. The fraction from the octave is thus
$$
 \ll 2^{-m}\sum_{k=0}^m2^{(1-\delta)k}\ll 2^{-\delta m}.
$$
Sum over the allowed octaves and use the geometric mean of
the two lower bounds on $u$. This gives (6) with
$\epsilon=\delta\tau/(2(1+\tau))$.

For even $y$, visits by initial halvings alone come from
$2^a y$ and cost $O(1/y)$ in proportion. This fits (6)
since $d(y)\le(\log_2 y)/\tau$. Otherwise the last odd input
is $v=(2^g y-1)/3$ for some $g\ge1$. An actual visit before
the stop requires $d(v)=g+d(y)$. Apply the odd estimate
at such $v\ge2^g y/6$, paying an extra factor
$O(2^{-2\epsilon g})$. Summing this geometric series at
finite $X$ proves (6).

## The threshold count

By (6), $\{R>t\}$ is finite for every $t>0$. Consequently
$Z_R$ has finite support and sums to zero, since each marked
site contributes once with each sign.

The sets $\{V>t\}$ and $\{\lambda>t\}$ are forward closed.
The first lies on finitely many paths from heads, by keeping
a finite set of heads with omitted mass less than $t$.
For the second use (5) and cover $\{R>t/2\}$ by the paths
starting at its finitely many sites and $\{V>t/2\}$ by the
same head argument.

For either marked set, each covering path meets the set in
a forward tail or the empty set. In a cyclic component keep
the entering segments and the whole cycle. In an escaping
component truncate the finitely many tails at one common
site after all mergers. Such a site exists by eventual
meeting and determinism. Every omitted marked site has just
one marked parent. There are no omitted marked parents of
retained sites. Thus the sum of one minus the number of
marked parents over the marked sites is a finite sum. It
equals vertices minus internal edges in the truncation,
one per marked escaping component and zero per marked cyclic
component. The local terms are $+1$ at sites with no marked
parent, $-1$ at sites with two, and zero elsewhere. In
particular there are at most as many mergers as positive terms.

For $\lambda$, the visitor sets of distinct positive terms
are disjoint. Otherwise the earlier of the two visits would
supply a marked parent at the later one by forward closure.
There are at most $1/t$ positive terms and therefore at most
$2/t$ terms in the support. Along any path in an escaping
component the visitor densities increase to $\rho_C$.
Indeed every finite set of heads in $C$ reaches a common
downstream site on that path. Its visitor density is at least
their total $\pi$ mass. These masses exhaust $\rho_C$, which
is also an upper bound. This gives the first equality of (1)
even when $t$ equals a component density.

At a nonperiodic $y$ the parent visitor sets partition the
visitors except for $y$ itself, so $\lambda_y-a_y=b_y$.
At a periodic $y$ the parent on the cycle has the full
component density $\lambda_y=a_y$. Hence $b_y$ is the density
of the outside parent if present, including ties. This proves
the second equality of (1), since the ordinary cycle is
$\{1,2\}$. Each extra cycle has an odd departure to some
$y>2$ with $y\equiv2\bmod3$. The outside parent $2y$ is prime
to three and has positive visitor density by L14132.

Thus a failure of convergence gives $I(t)\ge1$ at all
sufficiently small positive thresholds, while convergence
gives zero at every threshold. Both tests in (2) follow.

## Where the absolute error occurs

Put $D_t(y)=[\lambda_y>t]-[R_y>t]$. There is an absolute
$c>0$ such that
$$
 D_t(y)=[3\nmid y,\ y\in H]\qquad (y\le c/t).                   \tag{7}
$$
A multiple of three has only its successive doubles and itself
as visitors. For odd $y$ prime to three, strict arrivals at
tilt $\sigma$ have density $\gg1/y$ by L13814 (1).
They remain strict at tilt $\tau$. If $y\in H$, they stop
there and $R_y=0$. Otherwise they visit $y$ before the stop.

For even $y$ prime to three choose $3\le g\le8$ with
$2^g y\equiv4\bmod9$, possible since two has order six
modulo nine. Then $v=(2^g y-1)/3$ is odd and prime to three.
We have $v>2^{\tau g}y$ since $v/y\ge(8-1/2)/3$ and
$2^{\tau g}<2$. The intervening sites after the first step
are successive halvings. All have tilted value above that
at $y$, which itself is even and cannot be a head. Strict
arrivals at $v$ therefore visit $y$ before the stop with
density $\gg1/v\gg1/y$. Taking $c$ strictly below the
uniform lower constants proves (7).

In particular the local differences at one and two are
$+1,-1$ for small $t$, using $1\in H$ and $2,4\notin H$.
One can remove the low sites from the signed sum exactly.
Subtract $[\pi_y>t]$ from $D_t(y)$. This leaves a binary
function since a head has $R_y=0$ and $\lambda_y\ge\pi_y$.
It vanishes on $y\le c/t$ by the same strict arrivals.
Subtracting its incoming values gives
$$
 Z_\lambda(t,y)-Z_R(t,y)-Z_\pi(t,y)=0\qquad(y\le c/(2t)),
$$
since every parent is at most $2y$. This gives the stated
cutoff with the constant halved. As $\pi$ is a probability,
$[\pi_y>t]$ has finite support and $Z_\pi$ sums to zero.
Thus the sum of the three terms with the indicated signs
is still the escape count in (1). The term $L(t)$ remains
separate.

Now choose an escaping start $x$ prime to three, advancing
past an odd step if necessary. All $x_i=T^i x$ are distinct
and prime to three. There are infinitely many maximal runs
$[a,b)$ of dates with $x_i\in H$. Every suffix visits $H$
and each run consists of odd departures, so
$$
 2^{b-a}\mid x_a+1,\qquad b\le 2a+\log_2(x+1).
$$
Indeed $Tx_i+1=3(x_i+1)/2$ on those steps and $x_a\le2^a x$.
The next run begins at $b+d(x_b)\le b+(b+\log_2 x)/\tau$.
Hence the successive end dates grow at most geometrically.
For $b\le\lfloor\log_2(c/(tx))\rfloor$ both $x_{b-1}$ and
$x_b$ are at most $c/t$. By (7), $D_t(x_{b-1})=1$ and
$D_t(x_b)=0$. Thus the local difference at $x_b$ is at most
$-1$, since all other parent values of $D_t$ are nonnegative.
There are $\gg_{x,\tau}\log\log(1/t)$ such distinct ends.
This proves (3) for the original absolute sum, also giving
the lower bound of this order on its average over $[h,2h]$.

## Choosing the tilt

For (4) choose $0.906311<r<q<p$. We need
$$
                         \sum_z \pi_z^q<\infty .                \tag{8}
$$
Use the zero-correction descent bound of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
with its finite-place and integer inputs. Choose $0<v<1$
with $1-(1-0.906311)v<r$. Let $B$ be its time constant.
Choose rational $0<\tau<\sigma$ with $\tau(B+1)<1-v$.
Each $z\ge2$ in $H$ satisfies
$T^i z\ge2^{-\tau i}z\ge z^v$ through
$\lceil B\log_2 z\rceil$. Thus $\#(H\cap[1,X])\ll X^r$
and $\sum_{z\in H} z^{-q}<\infty$.

We use the fixed-duration estimate for the second family in
[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_proof|the proof of L13905 (6)]].
Here are the details at this tilt. Group $u\in H_\sigma$
by $P(u)=z$, $d(u)=h$ and $J_h(u)=j$. For $h>0$ set
$w=3^j2^{-h}$. The strict prefix gives
$$
 T^i u>2^{\tau(h-i)}z\quad(0\le i<h),\qquad
 w<2^{-\tau h},\qquad 0\le z-wu\ll_\tau1.
$$
Indeed $wu\le z$ and the affine correction is one third
of the sum, over odd departures $i<h$, of the multipliers
from $i$ to $h$. Each multiplier is at most $z/T^i u$.
Also $z/(wu)$ is the product of $1+1/(3T^i u)$ over those
departures. The same geometric bound gives $z/(wu)\ll_\tau1$,
so $1/u\ll_\tau w/z$.

The candidates lie in an interval of length $O_\tau(1/w)$.
Take $k=\lfloor\tau h\rfloor$, so $2^k\le1/w$ and $u\ge2^k$.
The parity count of (6) applies since $u\in H_\sigma$.
Cover the interval by $O_\tau(1/(w2^k))$ complete binary
periods of length $2^k$. The group has at most
$O_\tau(2^{-\delta k}/w)$ candidates and total $\mu$ mass
$O_\tau(2^{-\delta k}/z)$. Summing in $h$ and its $h+1$
possible counts $j$, and adding $u=z$ for $h=0$, gives
$\pi_z\ll_\tau1/z$. This proves (8).

## Paths with visits on both sides

For $0<t<1$ put $S=\{y:V_y>t\}$. The sites of $S$ with
no parent in $S$ use disjoint groups of head sources, by
the forward closure argument above. Each group has mass
greater than $t$ and hence sum of $q$ powers greater than
$t^q$ by subadditivity. By (8) their number is $O(t^{-q})$.
Apply the same finite graph truncation as in (1) before
counting mergers. This gives
$$
                       \sum_y|Z_V(t,y)|\ll t^{-q}.              \tag{9}
$$

From each site of $F=S\cap\{R>t\}$ keep its path up to the
first head in $H$. The union is finite by (6). Stop every
edge sequence at its head. Along the retained edges $d$
decreases by one, even on cycles, so this gives a forest.
All paths stay in $S$. At each terminal head $z$ we have
$\pi_z>t$ since $R_y\le\pi_{P(y)}$ for the originating site.
There are $O(t^{-q})$ terminal heads by (8) and $O(t^{-q})$
vertices with two incoming edges by (9). The leaves with
no incoming edge number the sum of these two counts by
edge counting. Each leaf belongs to $F$ and has path length
$O_\tau(1+\log(1/t))$ by (6). Their paths cover the forest.
This proves the first estimate in (4) and hence
$$
 \sum_y\min(R_y,V_y)^p
     =\int_0^1 |F|\,p t^{p-1}\,dt<\infty                         \tag{10}
$$
since $q<p$.

## Integrating the local differences

Write $E_t(y)=[\lambda_y>t]-[R_y>t]-[V_y>t]$.
Off cycles put $a=\max(R_y,V_y)$ and $b=\min(R_y,V_y)$.
By (5) the integral of $|E_t(y)|$ against $p t^{p-1}\,dt$
on $(0,1)$ equals
$$
                    b^p+(a+b)^p-a^p\le2b^p .
$$
On cycles the integral is $R_y^p$, with $R_y\le V_y$.
Subtracting incoming errors costs at most a second copy of
the sum of the absolute errors since each site has one image.
Thus (10) and
$$
 Z_\lambda(t,y)-Z_R(t,y)
       = Z_V(t,y)+E_t(y)-\sum_{Tu=y}E_t(u)
$$
give the required integral for $A$ by (9). The estimate
on $Z_V$ avoids summing the outgoing and incoming masses
separately on infinite paths.

For the integral of $L$ it suffices by (1) to sum
$\lambda_u^p$ over outside parents $u$ entering extra cycles.
Their $V_u$ use disjoint groups of sources, since a path
can enter a cycle only once. Thus $\sum_u V_u^p\le\sum_z\pi_z^p$
on this list. Also $R_u\le R_{Tu}+\pi_{Tu}$ by (5), and
these outside parents have distinct images. At the images,
$R_{Tu}\le V_{Tu}$, so (10) and (8) bound the sum of $R_u^p$
as well. Subadditivity now gives the desired sum.
Finally $p t^{p-1}\ge p(2h)^{p-1}$ on $[h,2h]$. The integral
on that interval tends to zero, giving the last assertion
of (4).
