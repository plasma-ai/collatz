---
name: theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers/_proof
desc: |
  Choose a common image date using the height divided by
  the merger budget. Count cuts with a weight for the first
  failure of the tilt. Apply the signed strict arrival formulas
  for the two clocks and test individual arrivals by the walk.
tags: []
sources: []
created: 2026-12-24T06:23:55Z
updated: 2026-12-24T06:23:55Z
---

# theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers/_proof

***

For [[theory/models_computation/tao_power_rate/L14539_first_visits_with_growing_mergers/_index|L14539]]
write $\log=\log_2$ and $\theta=\log 3$. Let $J_i(z)$ count
odd departures from $z$ through the first $i$ steps.

## 1. Occupation

For a finite set $E\subseteq G$ and integer $j\ge0$,
$$
                     |E|\le |T^j E|+jM.                       \tag{6}
$$
Indeed each step loses at most one site per merger since every
site has at most two parents. The successive images stay in $G$.

Write $I(n,X)$ for the number of distinct $T^n z$ with
$1\le z\le X$. By
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
there are fixed $K\ge1$ integral and $1/2<\xi<s_0<s$ with
$I(Km,2^m)\ll2^{\xi m}$ for all integers $m\ge1$. Take the
zero schedule in a common schedule bound with limiting upper
exponent strictly below $\xi$.

For $1\le X/M=L\le X^{1/50}$ and $X\ge32$ take
$h=\lceil40\log L\rceil$. Then $h\le\log X$. Each $h$-bit
parity word occurs once modulo $2^h$. Indeed adding $2^j$ to
a start preserves its first $j$ bits and changes its image
at $j$ by the odd number $3^{J_j}$, proving the assertion
inductively. Each word thus occurs at most $2X2^{-h}$ times.
The number of words with at least $3h/5$ odd departures
is at most $(5/2)^h(3/2)^{-3h/5}$ by weighting each one by
$3/2$. This is at most $2^{39h/40}$ since $5^{40}<2^{55}3^{24}$.
The other words give at most $2X2^{-h/40}$ images. Indeed
$$
 T^i z\le 3^{J_i(z)}(2^{-i}z+1),                              \tag{7}
$$
by summing the geometric series of additive terms after
division by $3^{J_i(z)}$, and $3^{24}<2^{39}$. Hence
$I(h,X)\le4X2^{-h/40}\le4M$.

Apply (6) to the sites up to $X$ at this short horizon. When
$L>X^{1/50}$ instead use $K\lceil\log X\rceil\ll1+\log L$
and the common image estimate. Bounded $X$ and $X<M$ are
immediate. This proves (1).

The logarithm in (1) is needed. Take $M=\lfloor X^{.97}\rfloor$
and $l=\lfloor(\log L)/4\rfloor$. Choose $M$ starts at most
$X/2^l$ whose first $l$ sites are all distinct within and across
the paths. A repeat at $i<j<l$ excludes at most $2^j$ starts,
since each $j$-bit word fixes two affine maps with different
slopes. This costs $O(l2^l)$ starts. Each previously chosen site
rules out at most $\sum_{i<l}2^i<2^l$ starts by inversion.
Greedy choice succeeds since $Ml2^{2l}=o(X)$. The selected
sites stay below $X$ since $Tz\le2z$. The full forward union
has at most $M$ mergers, and $Ml$ exceeds every fixed multiple
of $X^s+M$ for large $X$.

## 2. Counting cuts with a weight

Fix $0<\varepsilon<s$. Choose a positive rational $\tau\le1/128$
so small that
$$
               \xi+K\tau<s_0,\qquad 50K\tau<\varepsilon/2 .
$$
Let $\ell_z$ be the last integer date through which
$T^i z\ge2^{-\tau i}z$ holds continuously from zero, possibly
infinite. For $Y\subseteq G$ let $Z$ consist of starts $z$
visiting $Y$ through $\ell_z$. In $X/2<z\le X=2^m$, $m\ge0$,
write $B_z=1+\min(m,\ell_z)$. We claim
$$
 \sum_{\substack{z\in Z\\X/2<z\le X}}B_z
 \ll_\varepsilon
 \begin{cases}
 X & X<M,\\
 X^{s_0}+M(X/M)^\varepsilon & X\ge M .
 \end{cases}                                                   \tag{8}
$$

For $i\le m$, (7) and $z>X/2$ give
$T^i z\le3^{J_i(z)+1}2^{-i}z$. Thus $\ell_z\ge i$ forces
$J_i(z)\ge(1-\tau)i/\theta-1\ge3i/5-1$, using $3^5<2^8$.
The parity estimate in §1 costs only an extra factor $3/2$
for the unit shift. At most $O(X2^{-i/40})$ starts survive
through $i$. Sum this bound for $0\le i\le m$ when $X<M$.
It also suffices for bounded $X$.

For $X\ge M$, use $n=Km$ or $n=h$ according to the same
split as in §1. For $z\in Z$ let $t$ be the earlier of $n$
and its first visit. For each fixed $t<n$ all possible sites
$T^t z$ belong to $G$. Their images after $n-t$ further steps
are among $I(n,X)$ sites. Apply (6) once to the entire set.
There are at most $I(n,X)+nM$ possibilities, also valid at
$t=n$ by definition.

For fixed $t,J_t(z),T^t z$ we have
$$
 \begin{aligned}
 0&\le 2^t3^{-J_t(z)}T^t z-z\\
  &=z\left(\prod_{\substack{i<t\\T^i z\ {\rm odd}}}
               \left(1+\frac1{3T^i z}\right)-1\right)\\
  &\le z\left(\exp\left(\frac{n2^{\tau n}}{3z}\right)-1\right)
     \ll n2^{\tau n}.
 \end{aligned}
$$
Indeed the tilt holds up to $t$ and $n\le Km$, $K\tau<1/2$.
The possible integers $z$ therefore lie in an interval of
the indicated length. Counting the dates and odd counts
gives the unweighted bound
$$
                  \ll (1+n)^3 2^{\tau n}(I(n,X)+nM).           \tag{9}
$$

At $n=Km$ multiply (9) by $1+m$. The image part is
$O_\varepsilon(X^{s_0})$ by the strict exponent margin.
Since $m<50\log L$, the merger part is
$O_\varepsilon(ML^\varepsilon)$, absorbing the polynomial in
$1+m$ into the remaining power of $L$. At $n=h$ charge only
the first $1+h$ units of $B_z$ using (9) and $I(h,X)\le4M$.
This costs $O_\varepsilon(ML^\varepsilon)$ since
$40\tau<\varepsilon/2$. The remaining units cost
$O(X2^{-h/40})=O(M)$ by the survival estimate. This proves (8).

## 3. Change of clock

Use [[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423, proof (5) to (7) and §4]].
At each fixed $M$ its fiber assumption holds by (6), with
bound $1+jM$ at duration $j$. Its strict row estimates depend
only on the tilt and clocks. We use them before summing over
cuts to keep the dependence on $M$ explicit.

Cut a path at the earliest minimum of $2^{\tau i}T^i x$
through a visit. The prefix is a strict arrival at $z$ and
the suffix visits $Y$ through $\ell_z$. Subtraction at the
next visit leaves for each $z\in Z$ a positive term at its
first visit and, if present, a negative term at its first
visit strictly after $\ell_z$. Both terms use the minimum
recomputed through their own visit from $z$, since the strict
prefix before $z$ stays above $z$. Thus $w\le z$ for either.

For a visit at date $t$ from $z$, translate the two strict
rows by $t$ and $c_t=PJ_t(z)+Q(t-J_t(z))$ respectively.
After scaling the cost row by $r$, each translated row equals
a step of the same signed height $O(1/z)$ plus an error
$O(z^{-1}(1+j)^{-8})$ at offset $j\ge0$, zero before onset.
This includes $P=0$. Thus the first differences cost
$O(z^{-p})$ in summed $p$th powers for each row. At sampled
indices $k$ the errors still cost $O(z^{-p})$ since $a>0$
bounds the multiplicity by $1+\lceil1/a\rceil$.

For $Y=G$, put
$$
 E_t=\sum_{\substack{i<t\\T^i z\ {\rm odd}}}
                  \log(1+1/(3T^i z)).
$$
Since $c_t=at+b(\log(y/z)-E_t)$ is integral, the sampled
cost step starts where
$$
                n\ge t-\frac ba(\log(z/w)+E_t).
$$
The two steps differ on $O(1+\log(z/w)+E_t)$ dates.
L14423 §4 bounds this by $O_\tau(1+\log z)$, using bounded
reciprocal sum on a distinct segment and the bound on the
first tilt failure when finite. Also $\log(z/w)\le t$ and
$E_t\le t$. By forward closure the negative visit when present
is exactly at $\ell_z+1$. Hence for either sign the cost of
all three terms is $O_{\tau,P,Q,p}(z^{-p} B_z)$. For other
subsets use just the first differences.

By subadditivity of the power $p$, sum over $z\ge D$ using
(8). Above $D\ge M$ the dyadic series have ratios $2^{s_0-p}$
and $2^{\varepsilon-p}$, both below one. This gives (3).
For (2) take $\varepsilon=s/2$ and add the octaves below $M$,
at cost $O(\sum_{2^m<M}2^{(1-p)m})$. With the extra weight
use $w^{p-s}z^{-p}\le z^{-s}$ throughout.

## 4. Thresholds and deadlines

Visitor density cannot decrease along a forward edge.
By [[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof|L14411, the threshold support count]]
there are at most $2/t$ mergers above threshold $t$. Apply
(2) with that budget. By
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
we have $\lambda_y\ge c/y$ for $3\nmid y$ with absolute $c>0$.
Such sites up to $c/(2t)$ belong to $G$. Their contributions
$y^{-p}$ from $\Delta F_{y,y}(0)$ alone give the matching
lower bounds in (4).

For (5) use the same tilt as for (2). Cut at the earliest
tilted minimum through the individual first visit to $y$.
The cut site $z$ is odd since a halving decreases tilted height
and $y$ is odd. It belongs to $Z$ for the entire target set
since it visits at least $y$ through $\ell_z$. Its suffix to
$y$ determines both the minimum $w\le z$ and the count pair
to add to the strict prefix. Also $z$ itself qualifies at $y$
by the deadline, so at most $R$ such targets arise per cut.

By [[theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_proof|L14519, proof (6) and §3]]
the strict arrivals tested with that count shift cost
$O_\tau(1/z)$ in reciprocal mass, uniformly over the allowed
sets $A$. Indeed the strict kernel for weights $z/x$ is the
walk potential convolved with an error of bounded absolute
mass. The occupation bound applies at every shift. Including
all such prefixes only increases the bound. Sum over cuts
before taking each supremum. Subadditivity and (8) now give
$$
       \sum_{y,w}w^{p-s} A_{y,w}^p
           \ll_p R\sum_{z\in Z}z^{-s}\ll_p R M^{1-s}.
$$
For $M$ odd targets up to $2M$ take their full forward union,
deadlines zero and $A$ the origin. Then $R=1$ suffices and
the sum is at least a constant times $M^{1-s}$.
