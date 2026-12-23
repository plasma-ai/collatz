---
name: theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_proof
desc: |
  Match subset sums of the varying shifts to obtain fixed
  linear forms. Group rounded states by exponent at infinity
  and by date to exclude a rational relation.
tags: []
sources: []
created: 2026-12-23T00:42:23Z
updated: 2026-12-23T02:37:06Z
---

# theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_proof

***

Use the notation and mean drift hypothesis (1) of
[[theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_index|L14346]].
All logarithms are binary. The arithmetic input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Fix an integer $D\ge2$. For each $v\in\{\infty,2,3\}$ fix $D$
independent rational linear forms $L_{r,v}$ in $D$ variables. For fixed $\rho>0$ the nonzero
integer vectors $Z$ with
$$
 \prod_{v\in\{\infty,2,3\}}\prod_{r=1}^D|L_{r,v}(Z)|_v
       \le \|Z\|_\infty^{-\rho}
$$
lie in a finite union of proper rational subspaces. Use the
ordinary maximum norm and $|p|_p=1/p$. Primitivity is unnecessary.

## Choosing blocks

Set $w_i=x_i\bmod2$ and $s_i=\theta w_i-1$. For any disjoint
intervals $I$ of departures in $[0,N)$, let $P(I)$ be the
maximum absolute value of a prefix sum of $s_i$ in $I$. For each
fixed positive integer $h$,
$$
 \sum_I P(I)
 \le \frac1h\sum_{i=0}^{N-1}\left|\sum_{u=i}^{i+h-1}s_u\right|
              +2h\,\#\{I\}.
$$
Indeed choose a maximizing prefix in each interval. For each
residue class modulo $h$ use all complete length-$h$ pieces
starting in that class inside the prefix. The uncovered ends
cost at most $2h$ since $|s_i|\le1$. Average over the classes,
then sum over the disjoint prefixes. By (1) the left side is
$o(N)$ whenever the number of intervals is $o(N)$, taking $h$
to infinity last.

The exact log change at date $i$ is
$s_i+w_i\log(1+1/(3x_i))$. Since the states on an escape are
distinct positive integers, the total correction through $N$
is $O(\log(N+1))$ by the harmonic sum. Applying the prefix bound
to $[0,N)$ yields $\max_{i\le N}m_i=o(N)$.

Fix an integer $L\ge2$. Starting at date zero, partition into
successive blocks of $Lm_r$ departures at each new left endpoint
$r$. Here $m_i\ge1$ and $m_i\to\infty$, so the block count is
$o(N)$. Discard the incomplete last block and all blocks starting
before $\sqrt N$, at cost $o(N)$ by the maximum bound.
Choose $\eta_N\to0$ sufficiently slowly that
$\sum_I P(I)=o(\eta_N N)$ on this partition. Discard also
the blocks with $P(I)>\eta_N m_r$. They cost $o(N)$ departures
for fixed $L$.

In a remaining block put $m=m_r$, $X_t=x_{r+t}$,
$q_t=J_{r+t}-J_r$ for $0\le t\le Lm$, $q=q_{Lm}$ and $W=\theta q$.
Uniformly, $m\to\infty$ and $\theta q_t-t=o(m)$. The log identity
first gives $\log X_t\ge m-o(m)$ by positivity of the correction.
Its sum in the block is then at most $O(Lm\,2^{-m+o(m)})$, so
$m_{r+t}=m+o(m)$. Define
$$
 M_t=2^t3^{q-q_t}=2^{W+o(m)} .
$$
The exact increment of $M_tX_t$ is zero at an even input and
$2^t3^{q-q_t-1}$ at an odd input. Summing at most $Lm$ terms gives
$$
                    M_tX_t=3^q X_0+O(2^{W+o(m)}).             \tag{3}
$$

## Reducing to exact copies

Call a date bad if (2) fails in its numeral. At most $K$ errors
against a copy or a complement leave an exact run of length at
least $(\epsilon m_{r+t}-K)/(K+1)$ in that comparison. Fix
$0<\delta<\min(1,\epsilon/(2(K+1)))$. In the retained blocks
every bad date thus has an exact copy or complement of length
$\ell\ge\delta m$ for all large $N$.

Fix an integer $k>8/\delta$. We claim that for sufficiently large
$N$ no retained block contains $k$ bad dates with pairwise
distances greater than $(3k+10)m$. Suppose otherwise along a
sequence of blocks. Order the $k$ local dates $t$ and use this
order to index them throughout. At each choose such an exact
comparison, with lower positions $b,b+d$ where $d>0$. The
parameters $b,d,\ell$ may differ by date and block. Take
$\sigma=1$ for a copy and $\sigma=-1$ for a complement. Pass
to a subsequence fixing these signs.

Round the two values by
$$
 U=2^b\lfloor X_t/2^b\rfloor,\qquad
 V=2^{b+d}\left(\lfloor X_t/2^{b+d}\rfloor+(1-\sigma)/2\right).
$$
Then
$$
             2^{b+d+\ell}\mid V-\sigma 2^d U .                 \tag{4}
$$
After division by $2^{b+d}$ the two truncated words are equal
modulo $2^\ell$ for a copy. For a complement their sum is
$2^\ell-1$ modulo $2^\ell$, accounting for the added one.
This works also for overlapping words. In both cases
$|U-X_t|\le2^b$ and $|V-X_t|\le2^{b+d}$.

## Matching the shifts

Take all subset sums of the $k$ shifts $d$, including the empty
sum. On a subsequence each difference of two sums is constant
or tends to infinity in absolute value. This uses only finitely
many integer sequences. Identify sums differing by a constant
and choose a representative sum $a$ for each of the $v$ classes.
The representatives are sequences of exponents, one per vertex.
They satisfy $0\le a\le km+o(m)$, and distinct representatives
separate without bound. Each $d$ is now constant or tends to
infinity.

For a date with $d\to\infty$, draw a directed edge from $a$ to
$a'$ if $a'-a=d+c$ for a fixed integer $c$. Toggling this date
in a subset representing any vertex gives a neighbor. There are
no loops. Two successors of the same vertex would differ by a
constant, so there is at most one successor and likewise at
most one predecessor. Ignoring directions, take a maximal matching.
Every vertex belongs to a matched edge or is adjacent to one of
its endpoints. A matched edge and its neighbors cover at most
four vertices, so the matching has at least $v/4$ edges.
All graphs, matchings and constants $c$ are fixed along the
subsequence, even though the exponents vary.

We make integer coordinates indexed by the date and the vertex
used there. Each has the form
$$
                    Z_{t,a}=C\,2^a M_t R_{t,a}
$$
with a rounding position $p_{t,a}$. For each unbounded shift
use just the matched edges. For $a\to a'$ set
$$
        R_{t,a}=V,\quad p_{t,a}=b+d,\qquad
        R_{t,a'}=U,\quad p_{t,a'}=b .
$$
For a constant $d$ use all vertices, once each, and set
$$
         R_{t,a}=\frac{V-\sigma 2^d U}{1-\sigma 2^d},
              \qquad p_{t,a}=b+d .
$$
Take $C$ to be the product of the absolute denominators
$|1-\sigma 2^d|$ over the constant shifts, or one for the empty
product. It is fixed, odd and common to every coordinate.
Thus $C R_{t,a}$ is integral. In each case, writing $p=p_{t,a}$,
$$
 R_{t,a}=X_t+O(2^p)=X_t(1+o(1)),\qquad
 p\le m+1+o(m)-\ell .                                         \tag{5}
$$
For a constant shift the numerator has error at most
$2^{b+d+1}$ from $(1-\sigma 2^d)X_t$ and the denominator has
magnitude at least one. The common factor $C$ will preserve
the leading term across dates.

## The product of linear forms

At three take coordinate forms. Every valuation is at least
$q-q_t$. At two the baseline valuation of a coordinate is
$t+a+p$. For a constant shift the coordinate form gains at least
$\ell$ beyond this by (4). For each matched edge take the forms
$$
             Z_{t,a},\qquad Z_{t,a}-\sigma 2^{-c}Z_{t,a'} .
$$
The second evaluates to $C2^a M_t(V-\sigma 2^dU)$, so its
valuation is at least $t+a+b+d+\ell$. The two forms together
gain at least $\ell-c$ over their two baselines. These pairs
use disjoint indices within a date and give independent forms.
The total gain at two is at least
$kv\delta m/4-O(1)$, since each date uses at least $v/4$
pairs or $v$ single coordinates.

For an entry the combined baseline at two and three in binary
logarithms is
$$
             t+a+p+\theta(q-q_t)=W+a+p+o(m).
$$
At infinity group by vertex across all dates. By (3) and (5),
$$
          Z_{t,a}=C2^a3^q X_0+O(2^{W+a+p+o(m)}) .
$$
At each used vertex retain the coordinate of smallest $p$ and
subtract it from every other coordinate there, fixing the choices
on a subsequence. These forms are triangular after reordering.
Each difference costs at most $W+a+p+o(m)$ bits in log magnitude.
Only the retained entry can cost an additional $m+o(m)$ bits.
There are at most $v$ such entries.

The dimension and all three bases of forms are now fixed. The
product of the local absolute values is at most
$$
              2^{(v-kv\delta/4)m+o(m)} .
$$
The exponent has a strictly negative linear coefficient. Since
$Z$ is nonzero by (5) and $\log\|Z\|_\infty=O_{k,L}(m)$, this
is at most $\|Z\|_\infty^{-\rho}$ for some fixed $\rho>0$
on a tail. The Subspace Theorem gives a fixed nontrivial
rational relation along a further subsequence.

## Excluding the relation and covering centers

Clear the relation to integer coefficients $\lambda_{t,a}$.
Group by date, so the relation reads
$$
 \sum_t M_t B_t=0,\qquad
 B_t=C\sum_a\lambda_{t,a}2^a R_{t,a}\in\mathbb Z .
$$
In a date with nonzero coefficients, each used exponent occurs
just once. By (5) all ratios $R_{t,a}/X_t$ tend to one.
The largest exponent with nonzero coefficient
dominates the rest since the exponents separate without bound.
Consequently
$$
           1\le |B_t|\le 2^{(k+1)m+o(m)}
$$
for every participating date on a tail. Since $v_2(M_t)=t$,
the valuation of $M_t B_t$ lies between $t$ and
$t+(k+1)m+o(m)$. The earliest participating date has uniquely
least valuation by the chosen separation. This is impossible
in a zero sum, proving the claim on separated bad dates.

In each retained block a maximal separated selection now covers
all bad dates by fewer than $k$ intervals of radius $(3k+10)m$.
Discard centers within $2Am$ of either block end. Every remaining
center sees only dates in that block since $m_i\le2m$. Enlarge
the covering intervals by $2Am$ at each end to include all centers
that see a bad date. These intervals and both end strips cost
$O_{A,k}(m)$ centers per block, with a constant independent of $L$.
The discarded blocks cost $o(N)$ for each fixed $L$. Since full
blocks have length $Lm$, the upper limiting fraction of affected
centers is $O_{A,k}(1/L)$. Let $L$ tend to infinity to obtain (2).
This last limit needs no uniformity of the Subspace Theorem in
the block length factor.
