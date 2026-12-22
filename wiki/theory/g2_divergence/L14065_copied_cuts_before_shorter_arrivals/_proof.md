---
name: theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof
desc: |
  Project incoming words at a moving cut and sum arc lengths.
tags: []
sources: []
created: 2026-12-17T16:56:41Z
updated: 2026-12-17T16:56:41Z
---

# theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof

[[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_index|..]]

***

## Escape and walk estimates

Use the notation of the statement. Logs without subscripts are
binary. For a word of length $i$ acting on $v$, including signed
integers where appropriate, the affine formula gives
$$
 F_i(v)=v+R_i,\qquad
 R_i=\tfrac13\sum_{j<i,\ {\rm bit}\ j=1}G_j^{-1}.
$$
On an escape all states are distinct. Let $M_0(X)$ count those
at most $X$. Put $\beta=H_2(\alpha)<.95$ with binary entropy $H_2$.
At $b=\lfloor\log X\rfloor$ each word of length $b$ occurs at
most twice among these states by parity coding. If $J_b\le\alpha b-2$,
the image is at most $X/9+(3/2)^b-1\le X/2$ for large $X$,
using the all-odd upper bound for the affine correction.
These images are distinct. The other words number
$O(2^{\beta b}/\sqrt b)$ by Stirling and a geometric tail.
Iterating $M_0(X)\le M_0(X/2)+O(X^\beta)$ gives $M_0(X)=O(X^\beta)$.
For the numerical comparison, $\alpha>.63092$ and
$H_2(.63092)<.949964$. For the logarithms of $v=2,3,.63092,.36908$
use sixteen terms of $2\operatorname{atanh}((v-1)/(v+1))$ with
error at most $2(1/2)^{33}/(33(1-1/4))$.
The reciprocals therefore sum. Multiplying the factors
$1+1/(3T^i v)$ at odd departures proves that $F(v)$ is finite.
Since $F(v)\ge v$ the minimum $F_*$ exists and the ties $P$ are
finite. On these paths $F(T^i a)=G_i(a)F_*$, so $H_i(a)=\log G_i(a)>0$
for $i>0$ by minimality and unique factorization. The heights
tend to infinity by escape. Summing in octaves gives
$$
 \sum_{a\in P,k:H_k(a)\ge h} 2^{-H_k(a)}\ll_P 2^{-(1-\beta)h}.
                                                               \tag{1}
$$
Indeed $1/G_i\le F_*/T^i a$ and $T^i a\ge G_i$.

The [[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|proof of L14061]],
through (2a), gives an upper bound $O((1+u)(1+t)^{-1/2})$ for
the independent walk starting at $u\ge0$ to stay nonnegative
for $t$ steps. With one specified endpoint $v\ge0$ the bound is
$O((1+u)(1+v)(1+t)^{-3/2})$. Only this elementary estimate and
the parity bijection are used from that proof.

The probability of the conditioning event is
$\gg_C b_*(1+m)^{-\gamma}$ with $(\gamma,b_*)=(1/2,1)$
or $(3/2,1+z)$ for a pinned endpoint. Indeed the atom at
an attainable $z$ in the stated range has probability
$\gg_C(1+m)^{-1/2}$ by Stirling. Given that endpoint, rotations
preserve the law. A word has at least $\max(1,z/(\theta-1))$
good rotations counted by index. Scan the strict record lows
backwards from $z$ to the path minimum. Each decrement is at
most $\theta-1$. Those landing strictly below the minimum plus
$z$ cover at least $z$ in all, and give valid cuts since the
wrapped part also stays nonnegative. Here $z>0$ by irrationality.
Summing over central positive endpoints gives the unpinned bound.

Under either conditioned law,
$\mathbb E\sum_{s=0}^m2^{-Y_s/2}=O_C(1)$. Indeed apply the two
walk bounds on either side of $s$ and divide by the conditioning
probability. Sum $(1+y)^2 2^{-y/2}$ on that date's grid of heights
$y\ge0$ of spacing $\theta$. The remaining time sum is bounded
by the convolution
$$
 \sum_{s=0}^l (1+s)^{-3/2}(1+l-s)^{-\gamma}\ll(1+l)^{-\gamma},
$$
by splitting at $l/2$.

## A common bound for all incoming words

Fix $a,k,m$ and one allowed law. We will bound the probability
of a violation of (2) by any witness, without conditioning on
badness. On words with no witness it holds vacuously.

For a witness, every positive departure prefix of $x$
has gain above one. Reset $w$ to the last smaller site before the
meeting and $t$ to its remaining duration, still at most $n+L$.
Thus $t\ge1$ and $w\ge(2x-1)/3$. Define
$$
 d=t-n,\quad K=k+d=t-m,\quad e=J_n(x)-J_t(w),\quad
 \lambda=2^d3^e=G_n(x)/G_t(w)=F_t(w)/F_n(x).
$$
For $u_*=\max(0,-K)\le u\le m$ put $D'_u=\log(\lambda G_{K+u}(w))$.
With probability at least $1-\varepsilon/2$, uniformly in the length
and law and simultaneously for every witness, we claim
$$
           \sum_{u=u_*}^m 2^{H-D'_u}\ll_{\varepsilon,C}1.       \tag{2}
$$

Match $u$ to $s\in[0,m]$ if the remaining visitor and sampled
suffixes have the same odd count. Matched indices $u$ form a
final interval since the available sampled counts run from zero
through $J'_m$. For any match put $y=Y_s$ and $\Delta=u-s$.
Comparison with the common endpoint gives exactly
$D'_u=H+y-\Delta$. For $\Delta\ge0$, the two suffix offsets
satisfy $R_X\equiv2^\Delta R_V\bmod 1$, since the sites at
both cuts are integers.

Restrict to $\sum_s 2^{-Y_s}\le M$ at cost $O_C(1/M)$.
At fixed $s,u,y$ with $\Delta\ge0$ a visitor suffix admits at
most $1+2^y M/3$ sampled suffixes, since $0\le R_X\le2^y M/3$
and each offset determines the starting residue modulo
$2^{m-s}$ by integrality of the endpoint and the odd denominator
of the offset. This determines the word. Each admitted sampled
suffix has independent probability exactly $2^{-b\Delta}$ times
the visitor suffix probability, where $b=-\log(1-\alpha)>1$.

Test for any such visitor suffix whose incremental heights stay
at least $-v$, where $v\ge0$ depends only on the specified data.
The prefix bound, counting comparison, suffix bound and
conditioning denominator give probability at most a constant
depending on $C$ times
$$
 M2^{y-b\Delta}(1+y)(1+v)(1+v+\Delta)
 \frac{(1+m)^\gamma}{(1+s)^{3/2}(1+m-u)^\gamma}.               \tag{3}
$$
Indeed the pinned visitor increment is $z-y+\Delta$ so the
endpoint factor costs at most $(1+z)(1+v+\Delta)$. At fixed
$\Delta$ the time factor sums to $O((1+\Delta)^\gamma)$ by
convolution at $m-\Delta$. The test requires no union over
earlier words, lifts or durations.

If some matched $D'_u<H-A$ for $A>1$, take a minimizing
matched index. Then $\Delta>y+A$ and one can take $v=0$.
Summing (3) over $0\le y<\Delta-A$ at each date and over
times and $\Delta$ costs $O_C(M(1+A)^{10}2^{-bA})$.
Indeed the height sum contributes at most
$O((1+\Delta)2^{\Delta-A})$ and $b>1$.

For the remaining matched cuts with $\Delta>y/2$ take $v=A+y$,
since all later matched heights are at least $H-A$. Weight (3)
by $2^{\Delta-y}$ to bound the expectation of the sum of such
weights over successful tests. The factor $2^{-(b-1)\Delta}$
absorbs all polynomials, with $0\le y<2\Delta$.
This common sum dominates the contribution for every individual
witness by choosing one match per $u$. The complementary range
$\Delta\le y/2$, including negative values, contributes at most
$O(\sum_s2^{-Y_s/2})$ by geometric summation over $u$.
If any unmatched indices precede the first match $u_0$, one
can choose $s=0$ there since the remaining count drops by at
most one. Thus $u_0\le A$ and all earlier heights are at least
$H-\theta A$. Choosing $M$, then $A$, then applying Markov to
the common sums proves (2), also retaining the bound on the
sampled reciprocal sum.

## Projecting the visitor

On that event put $j=\max(0,K)$. Formula (2) yields
$0\le F_n(x)-F_j(w)/\lambda\ll2^{-H}$. Also
$$
 2^j x>2^j w\ge T^j w
      =2^{D'_{u_*}} F_j(w)/\lambda\gg 2^H x.
$$
Thus $j\to\infty$ and $K=j$. The copied prefix gives
$F_n(x)=x-a+F_k(a)+O(2^{-H})$, so $\lambda\ge w/F_n(x)\ge1/2$
eventually because $x\ge a+2^k$. Hence $-e\le(d+1)/\theta$,
with $e\ge0$ for $d\le0$. The trits ensure that
$\lambda(x-a)$ is an integer multiple of $2^K$.

Put $p=w-\lambda(x-a)$. It has the first $K$ departure bits of
$w$ and $F_K(p)/\lambda=F_k(a)+O(2^{-H})>0$ by translation.
The signed map preserves nonpositivity, so $p>0$. If $\lambda>1$,
the positive integer $(\lambda-1)(x-a)$ is divisible by
$2^{\min(k,K)}$, impossible since $p<a-2^{\min(k,K)}$.
Thus $\lambda\le1$ and $p\le F_*+1$. Every eventually periodic
positive path has $F_K\to\infty$ by repeated odd corrections.
Any other positive $p$ escapes, and those with $F(p)>F_*$
are likewise excluded for large $k$ by the finite list.
So $p\in P$.

## One edge per covered vertex

Call a cut good if its supremum of bad probabilities is at most
$\varepsilon$, regardless of arc. Take a large fixed threshold $h$.
From each cut with $H_k(a)\ge h$ that is not good choose one law
with bad probability above $\varepsilon$. Intersect with (2).
This gives a deterministic edge $(a,k)\to(p,K)$ with $p\in P$, $d=K-k\le L$,
$\lambda=2^d3^e\in[1/2,1]$, and common constants $D\ge1,A$ such that
$$
 H_K(p)\ge H_k(a)-D,\qquad
 |F_K(p)-\lambda F_k(a)|\le A2^{-H_k(a)}.                       \tag{4}
$$
The height inequality follows from $D'_0=H_K(p)+\log\lambda$
and the term at zero in (2). When $d=0$ necessarily $\lambda=1$ and $p<a$. No simultaneous
choice of a sampled word at several vertices is needed.

Put $E=-\log_2\lambda\ge0$ and $f(a,k)=\log_2 F_k(a)$. Then
$E=f(a,k)-f(p,K)+O(2^{-H})$. For $d>0$,
$E\gg d^{-\nu}$ with the logarithm input, or $E\gg2^{-d}$ from
integer separation alone since $3^{-e}\le2^{d+1}$.
For $d>0$ and $d'=-b<0$ the two costs satisfy
$$
                       d E'+b E\ge\theta.                       \tag{5}
$$
Indeed the left side is positive and is an integer multiple of
$\theta$. For the half-height cap use
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
which gives $\|d\alpha\|\gg d^{-\nu}$ with $\nu=13.3$ by taking
the nearest integer $u$ to $d\alpha$ and bounding $|u\theta-d|$
for $u\asymp d$. Equation (1) above uses only the elementary count.

## No directed cycles above the cutoff

Give one outgoing edge to each high vertex that is not good.
Good vertices and those below the cutoff are roots.
In a simple cycle there is at
least one positive lag because the clock returns and zero lags
strictly decrease the tie integer. Set $M$ equal to the largest
source height among **positive** edges. Total cost is $o_h(1)$
by (4), (1) and telescoping. Some vertex has height below $M/2$.
Otherwise total cost is $O(2^{-(1-\beta)M/2})$, too small for
the positive edge at $M$, even using $2^{-M/100}$ in the small-cap
case. From that edge to the first such drop takes at least
$M/(2D)$ steps. Each block of $|P|$ consecutive edges there
contains a negative lag. Indeed otherwise a repeated tie has a
nondecreasing date and hence a nondecreasing $f$ between its
occurrences. The intervening cost is $O_P(2^{-M/2})$. There
must be a positive lag in that loop, which costs more by the
same comparison since its source height is at most $M$.

Let $n_\pm$ count strictly signed lags and $D_\pm$ their total
absolute lengths. Summing (5) over opposite pairs gives
$\theta n_+n_-\le D_+\sum E$, since $D_+=D_-$ on the cycle.
But $D_+\le n_+M/2$. Thus $n_-=o_h(1)M$, contradicting the
lower bound from the drop for all sufficiently large $h$.

## No infinite simple path above the cutoff

Along a simple path the clocks tend to infinity by finiteness
of $P$, and all $f$ tend to $\log_2 F_*$. From any vertex the
total remaining cost is at most the sum of absolute errors from
there on, since its $f$ is at most this limit. Positive edges must
occur infinitely often. Their heights tend to infinity.

Start at any sufficiently late positive edge of height $M_0$.
Stop at the first vertex below half the running maximum of the
positive source heights since this start, testing the height
before adding the current edge. Such a drop must occur by (1)
and the cost of the initial edge. Denote the final maximum by $M$.
The prefix to the stopping vertex contains $\gg_P M$ negative
edges after the last maximum by the block argument. Take the
whole prefix from the original fixed initial vertex of the path,
of date $k_0$, choosing the late start at a record among positive
sources so that the upper cap holds throughout. We have
$D_-\le D_++k_0$. By (5),
$$
 \theta n_-\le(M/2+k_0/n_+)\sum E .
$$
The entire path cost is $o_h(1)$ and $k_0$ is fixed. Let $M_0$
tend to infinity. This contradicts the same lower bound for
sufficiently large fixed $h$.

## Phases on a circle

Map each vertex to $\log_3 T^k a\bmod 1$. An edge spans a circular
arc of length $O(2^{-H})$ since
$$
 \log_3(T^K p/T^k a)=
 e+J_K(p)-J_k(a)+\log_3(F_K(p)/(\lambda F_k(a))).
$$
Every chain terminates at a good vertex or below $h$. Each tree
including its root is connected after drawing these arcs. The
sum of all arc lengths can be made arbitrarily small by (1).
Each tree has closure of length at most its sum of arc lengths,
since the vertices are countable and a connected proper subset
of a circle becomes an interval upon cutting at a missing point.
The phases on each escaping tie are dense since they equal
$\log_3 F_* -k\log_3 2+o(1)$ modulo one. In any open arc take
an inner arc and make total arc length smaller than its width
and its margin to the boundary. If there were only finitely many
good vertices in the outer arc, all vertices in the inner arc
would reach finitely many roots there. The finite union of
their tree closures could not contain the inner arc, impossible.
This suffices for the elementary smaller cap.

## Summability for the count

Now use the half-height cap. For $.90679804<s<1$,
$$
                  \sum_{a\in P,i\ge0}G_i(a)^{-s}<\infty .
$$
Indeed use [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886 proof (E)]]
with an intermediate exponent and the zero correction schedule.
At the corresponding fixed multiple of the bit length the images
of distinct sites on each escaping path remain distinct. Thus
the number of sites below $2^b$ on each such path is eventually
at most $2^{s' b}$ for that intermediate exponent $s'<s$.
Sum by octaves using $1/G_i(a)\le F_*/T^i a$.

## Clock bound

Every simple chain from time at most $N$ ends by $C_P N$, uniformly for large $N$.

In fact total cost is bounded uniformly by (4) and
telescoping, since $1\le F_i\le F_*$. Choose $0<a_0<1/(1+\nu)$
and put $Y=N^{a_0}$. The total positive lag from sources of height
at most $2Y$ is $O(Y^{1+\nu})=o(N)$ by the logarithm input.
Consider maximal consecutive edge blocks at source heights
at least $Y$. A completed block ending at a vertex below $Y$
with a largest positive source height $M>2Y$ must have negative
net lag. Otherwise $D_-\le D_+$ there. The total cost on the block
is merely bounded in general. On this block it is actually $o(1)$
since both end dates tend uniformly to infinity, by the height
floor at the last edge, and all errors sum to $o(1)$ by (1).
Thus the determinant inequality gives $n_-=o(M)$. But the drop
from $M$ to below $Y$ gives $\gg_P M$ negative edges as in the cycle
proof. Hence all positive net increases outside a terminal high
block total $o(N)$, counting individual low edges and whole completed
blocks. We only need the terminal date, not the maximum within a
completed block.

In a terminal high block start at a date at most $N+o(N)$.
Until the first date exceeding $C_P N$, each positive lag costs
$\gg_{C_P}N^{-\nu}$ since each source height is $O_{C_P}(N)$.
But errors throughout the block are $O(2^{-(1-\beta)Y})$.
Every return to a tie must strictly decrease its date. Otherwise
the cost over the return is exponentially small by monotonicity
of $F$ on that path, so it contains no positive step and then
only zero steps, impossible. This applies up to and including
the first violating arrival. New date maxima occur only at a
first appearance, each multiplying the current maximum by at
most $1+(\theta-1)/2<2$. Choose $C_P=2^{|P|+2}$ to preclude
a first violation. This proves the endpoint bound.

## Separated phases

Fix a nonempty inner arc with positive margin inside the desired
arc. Increase the fixed height cutoff so the total selected arc
length is less than the margin and sufficiently small compared
with the length of the inner arc. Only finitely many low roots
are introduced by doing so.

Let $q$ be a convergent denominator of $\log_3 2$ and
$N=\lceil\delta q^{1+s}\rceil$ with any fixed $\delta>0$. On
one fixed tie partition $[N/2,N]$ into disjoint blocks of $q$ dates,
discarding at most one partial block. The sum of the $s$-powers
of the increments of $\log_3 F_i$ over this tail tends to zero.
Thus only $o(q^s)$ blocks have total variation above $1/(8q)$.
In any other block the phases are mutually separated by
$3/(8q)$ or more by best approximation. At least a fixed multiple
of $q$ lie in the inner arc. Indeed this holds by uniform
equidistribution of the irrational rotation over any initial
phase, even after the uniformly vanishing perturbation.

Fix one such block of $q$ dates. Follow the corresponding
chains to their roots. The roots lie in
the desired arc since each chain travels less than the margin.
Each root with a total arc length $l$ in its tree accounts for
at most $1+8ql/3$ of these phases by connectedness and separation.
Since the total length is sufficiently small, at least $c q$
distinct roots are required, with $c>0$ independent of $\delta$.
Only a fixed finite number are low. The clock bound places the
others by $C_P N$. Letting $\delta$ decrease proves the claim.

For any sufficiently large $X$ use the last convergent denominator
$q\le (X/(2C_P\delta))^{1/(1+s)}$. Since $q_{\rm next}\ll q^\nu$,
the same conclusion gives
$U(X)\gg\delta^{-1/(\nu(1+s))}X^{1/(\nu(1+s))}$
with a constant independent of fixed $\delta>0$ for all $X$
past a threshold depending on $\delta$. Thus even the ratio
at this smaller exponent tends to infinity.
