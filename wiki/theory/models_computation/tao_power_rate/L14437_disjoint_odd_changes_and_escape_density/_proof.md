---
name: theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density/_proof
desc: |
  Reserve disjoint dyadic intervals by sending a path just below
  a power of two onto the powers of two. Control the resulting
  cycle labels first as one countable vector and then at a finite
  entrance for each fixed map. Apply the construction to a
  rule with a growing odd orbit to test uniformity.
tags: []
sources: []
created: 2026-12-23T03:05:34Z
updated: 2026-12-23T03:05:34Z
---

# theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density/_index|L14437]].
The construction is elementary. The visitor test uses L13806.
For the two-start limits we also use the density and entrance
laws and the finite-mark comparison listed on the card.
Section 5 uses only the construction, the density of visitors
to five and the endpoint power profile for fixed maps.

## 1. Settling one start at a time

A nonrepeating orbit on positive integers eventually leaves any
finite set. If two maps differ at only finitely many sites, a
tail of any escape under either one is an escape under both.
This proves the assertion about finite changes.

Number the pairs $(j,x)$ of positive integers from one, in order
of increasing $j+x$, breaking ties by increasing $j$. For each $j$
keep a finite protected set on which all future steps are settled.
Include the cycle in each settled path. Initially protect $1,2$
for every map. At any finite stage only finitely many other sites
are protected, and each changed site is protected for its own map.

At stage $s$ for $(j,x)$ choose the least integer $\ell\ge2$ such
that $2^\ell$ exceeds $s$ and every protected site of every map.
From $x$ follow $T$ until the first of the following tests succeeds,
in the indicated order.

1. The site is protected for $j$.
2. The site has already occurred on this path.
3. The site is odd and equals $w$ with
   $2^p(2^\ell-1)<w<2^{p+\ell}$ for some integer $p\ge1$.

In the first two cases protect the path for $j$ without changing
any step. It leads to a settled path or closes a cycle. In the third
case add to $R_j$ all odd sites of
$$
               w,Dw,\ldots,D^{p-1}w .
$$
Since $D^i w=\lceil w/2^i\rceil$, each site shown exceeds $2^\ell$
and $D^p w=2^\ell$. The even steps already agree with $D$.
The chain therefore reaches the powers of two and then one.
If it intersects the preceding path, take the first newly changed
site encountered from $x$. Its entire suffix follows the chain
and the powers of two. This also handles a return to a site on
that preceding path, since every step of the chain is settled.
Protect the actual path from $x$ and the whole chain for $j$,
including any skipped portion.

An odd site above one lies in the interior of its dyadic interval.
The map $D$ sends $(2^a,2^{a+1}]$ into $(2^{a-1},2^a]$ for $a\ge1$.
Thus the changed sites in a chain occupy distinct intervals.
Every later chain begins its range above a power of two exceeding
all these sites. This proves disjointness and the joint bound.

To prove termination, an infinite search would give a distinct
positive $T$ path, hence one tending to infinity. There are
infinitely many odd sites $y_i$ since successive halvings of
a positive even integer end at an odd integer. At these sites
$$
 \log_2 y_{i+1}\equiv
 \log_2 y_i+\log_2 3+\log_2(1+1/(3y_i))\pmod1 .
$$
The arc $(1+\log_2(1-2^{-\ell}),1)$ has positive length.
The irrational rotation by $\log_2 3$ enters its middle third
from every point in a bounded number of steps. Indeed the inverse
translates of the open middle third cover the circle, so finitely
many suffice. The errors accumulated over that fixed number of
steps tend uniformly to zero along the tail. A sufficiently late
block must enter the original arc with $y_i$ so large that the
corresponding $p$ is at least one. This triggers the third test.

Each stage thus terminates. A query at a site $w$ is decided by
the end of stage $w$, for every individual set and for the union.
Every start has its own stage for each map. All changed sites lead
to one, so a cycle cannot contain a changed site. An escaping
original trajectory avoiding $R_j$ would be unchanged under $T_j$,
which is impossible. Applying this to every tail shows that an
escape visits each set infinitely often, always at distinct
sites. An eventually periodic trajectory has only finitely many
sites and meets only finitely many sets.

If $T$ has only its ordinary cycle, this construction makes all
the maps converge to one. Conversely, a further cycle would have
to meet every set of any disjoint family forcing convergence to
one, impossible for a finite cycle.

## 2. Unrestricted visitors and the limiting label

For any countable label $f$ with $f(Tx)=f(x)$ outside the union
of the $R_j$, L13806 applies with $m_a=1$, since
$\sum_{a\ge0}2^{-a/2}<\infty$. Thus its law under $\Pr_X$ converges
in total variation on its countable range.

If there is no escape, label $x$ by the finite set of indices
whose sets its original orbit visits. This label has the property
just stated. Under its limiting law the probability of any index
at least $J$ tends to zero. Total variation makes this bound
uniform for sufficiently large $X$ up to an arbitrarily small
error. The remaining bounded $X$ involve finitely many starts,
each with finitely many indices. This proves (1). Conversely,
an escaping start $x$ would contribute at least $1/x$ to the
supremum for every $J$ by taking $X=x$.

For any $j$ put $f_j(x)$ equal to the minimum of the eventual
$T_j$ cycle. The vector $f=(f_j)_{j\ge1}$ takes values in the
countable image of the positive integers. Outside the union of
the changes a $T$ step preserves this whole label. Every vector
in that image is eventually constant. For an original escape,
each modified path encounters a change and reaches one. For an
original periodic tail, only finitely many coordinates can differ
from the original cycle minimum. Write $f_\infty$ for this eventual
value. Under the limiting law of $f$, supported on the same image,
$$
                \Pr(f_j\ne f_\infty)\longrightarrow0.
$$
Consequently the limiting laws $\nu_j$ of the individual $f_j$
converge in total variation to the limiting law of $f_\infty$.

By L14130 each invariant set has density equal to its mass under
one probability law on the positive integers, that of the first
tilted minimum with tilt $1/16$. Thus the component masses add
over arbitrary subfamilies. In particular the limiting law of
$f_\infty$ gives one mass $p_1+e$ at one and a mass $p_C$ at the
minimum of each extra cycle. Different cycles have different minima.

## 3. The limit at fixed index

Fix $j$. Along the original path starting at $x$, let $Z_j(x)$
be its first site in $R_j$, with value zero on avoidance. Its
defects are in $R_j$, so Section 2 gives tightness of $Z_j$ as
$X\to\infty$. Let $h_M$ be the first original entrance date in
$[1,M]$, infinite if none. A miss forces the original tilted
minimum site to exceed $M$. By L14130,
$$
 \lim_{M\to\infty}\limsup_{X\to\infty}
 \Pr_X\{Z_j(x)>M\text{ or }h_M(x)=\infty\}=0 .
 \tag{5}
$$
The same holds at $5x$, since counting multiples of five through
$5X$ costs at most the factor $\lfloor5X\rfloor/\lfloor X\rfloor$
against the full sample there.

On the complementary event, no change occurs strictly before
entrance. A change at entrance itself is allowed. Hence
$f_j(x)=f_j(T^{h_M(x)}x)$. The right side, with a dummy value
on a miss, is a finite label invariant under $T$ off $[1,M]$.
Code it by distinct bounded reals, extending by zero on nonpositive
integers. Under the stated Subspace Theorem hypothesis, L14138
gives two independent limiting draws at $x,5x$ since
$5\notin2^{\mathbb Z}3^{\mathbb Z}$. Taking $X\to\infty$ first
at fixed $M$, then $M\to\infty$ in (5), gives convergence of
$(f_j(x),f_j(5x))$ in total variation to $\nu_j\otimes\nu_j$.
Indeed the marginal law of the finite label also tends to $\nu_j$
in this iterated comparison, by the same error at $x$.

Choose $c$ strictly between $1/(1-\tfrac12\log_2 3)$ and five.
This is possible since $3^5<2^8$. By L14131 a finite $h_M$
exceeds $c\log_2 X$ with probability tending to zero for fixed
$M$. For $5x$ apply the same statement at $5X$, with a constant
strictly between the lower endpoint and $c$. From the finitely
many entrance sites, the additional times under $T_j$ to their
cycle minima are bounded at fixed $M,j$. Thus both minima occur
by the deadline except on a set of probability tending to zero,
by (5).

A common site implies equal cycle minima. Once both minima have
been visited, equality is also sufficient. Reaching one means the
cycle minimum is one, and in that case the visit to the minimum
suffices. The limits at fixed $j$ are therefore
$$
       \nu_j(1)^2,\qquad \sum_y\nu_j(y)^2.
$$
Total variation convergence in Section 2 now gives the left column
of (2).

## 4. Taking the map index first

At fixed $X$ the finitely many original paths through the deadline
use finitely many sites. Disjointness implies that for all large
$j$ both lists agree with the original ones for every sampled $x$.

Code the original component by a distinct bounded real for each
component. This is an invariant mark, so L14138 gives independent
limiting components at $x,5x$. L14131 at the target one puts all
but a vanishing fraction of eventual visitors there by the deadline.
For the common-site event equal components are necessary. Truncate
both paths at entrance in $[1,M]$ as above. For each pair of
entrance sites in the same component, choose a common downstream
site and finite times to it from the pair. These times have a
finite maximum at fixed $M$, so the same time margin proves
sufficiency up to vanishing error as $X$ and then $M$ grow.
This proves the right column, including the separate contributions
from escaping components.

Finally the escaping component squares sum to at most $e^2$.
Thus both left limits exceed or equal their right counterparts by
at least $2p_1e$. If $e=0$ the columns agree. By L14133, $p_1>0$
and any escape gives $e>0$. The same positivity for any extra
cyclic component shows that $p_1+e=1$ exactly in the absence of
extra cycles.

## 5. Nonuniformity of the endpoint powers

Start with $z_0=5$. Let $z_{i+1}$ be the least odd integer
strictly above $Tz_i$. Define $F(z_i)=z_{i+1}$ and use $T$
elsewhere. The sequence is increasing and computable, so its
range is decidable. Since $z_{i+1}>3z_i/2$ and $(3/2)^2>2$,
at most two selected sites lie in any dyadic interval.

Every original visitor to five follows $T$ until first reaching
a selected site and then escapes under $F$. By L14132 the
visitors to five have positive density. By L14086 (4) the escape
density of $F$ exists, so $\xi_F>0$.

Run Section 1 again with $F$ as the starting rule, using new
pairwise disjoint replacement sets. The even steps and the
cycle $1,2$ are unchanged. At odd $y$ we have
$F(y)=3y/2+O(1)$. Thus the increments of the binary logarithm
at odd sites of any nonrepeating path still equal
$\log_2 3+o(1)$ modulo one. This is all the termination proof
needs. The resulting $F_j$ have only eventually periodic paths.
The union of their replacement sets accounts for at most one
additional odd site per dyadic interval across all maps.
Together with the selected sites this gives the stated
decidable set. Disjointness of the replacement sets gives
pointwise convergence to $F$.

For any one of $G=F,F_1,F_2,\ldots$ the number of changes from
$T$ through $Y$ is $O(\log(2Y))$, so L14086 (4) applies, for
example with $\eta=1/2$. Use the notation of (3) and take
$t=N$, $\delta=kd$ for fixed $k\in\{1,2,3\}$. Then
$\delta\to0$, $R\delta\to\infty$, $\delta\ln R=ka\to0$
and $1/(R\delta)=a/k$. Since the normal distribution function
is $1/2$ at zero, writing $\phi$ for the standard normal density
gives
$$
 S(1+kd)=\frac12+
 a\left(\frac{\phi(0)}{kg\ln 2}-\frac{k\xi_G}{2}\right)+o(a).
$$
The coefficients $-1,4,-3$ sum to zero and have zero sum
against $1/k$. Their sum against $k$ is $-2$. Therefore
$P_b(G)\to\xi_G$ for each fixed map. In particular the limit
for each $F_j$ is zero.

For each fixed $b$ the sample and all its paths under $F$
through date $N$ use only finitely many sites. For all large
$j$ no replacement for $F_j$ touches any of them. Hence
$P_b(F_j)=P_b(F)$ eventually at this $b$. Taking $b$ to infinity
now gives the other limit in (4). In particular
$\liminf_b\sup_j|P_b(F_j)|\ge\xi_F>0$.
