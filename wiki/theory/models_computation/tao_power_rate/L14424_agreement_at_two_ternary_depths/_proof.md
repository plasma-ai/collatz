---
name: theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths/_proof
desc: |
  Group ternary counts by the difference of two durations.
  Compare two delayed paths on successive parts of a rational
  grid, retaining their final integer records. Average a unit
  rotation on separated shells before dividing out powers of
  three.
tags: []
sources: []
created: 2026-12-23T03:09:34Z
updated: 2026-12-23T03:10:27Z
---

# theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths/_index|L14424]].
We first replace the finite list by consistent laws at every
precision. Use the shortcut $T(x)=x/2$ for even inputs and
$T(x)=(3x+1)/2$ for odd ones, taking parity at two.
A calculation with two delayed starts will give
both the diagonal second moment and separation for nonzero
clock shifts. This only requires rotations by powers of two
whose exponents are $o(\sqrt m)$.

## 1. The joint grid law

For $n\ge0$ let $P_n$ assign mass $2f(v)/3^n$ to each
$v=a/3^n$ with $a$ positive and odd. These are probability
laws by [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]],
which also gives $f(v)\asymp(1+v)^{-2}$ for $v>0$,
left continuity and
$$
 f(x)=\tfrac13\sum_{g\ge1} f((2^g x-1)/3)
$$
with zero extension. For numerator $y$ at denominator $3^n$
the inverse numerator at denominator $3^{n+1}$ and gap $g$
is $2^g y-3^n$. It is odd and only positivity must be checked.
Thus one return sends $P_{n+1}$ to $P_n$.

At depth $n$ retain the root $z=S^n v$ and the residue
$-2^{-G_n(v)}a\bmod 3^n$. Write $F_{z,n}$ for the density of
this joint mass as a function of the residue, so
$$
 F_{z,n}(t)=
 \sum_{\substack{a>0\ {\rm odd},\ v=a/3^n,\ S^n v=z\\
                 a\equiv-2^{G_n(v)}t\bmod 3^n}}2f(v),\qquad
 \int F_{z,n}\,d\lambda=w_z.                                  \tag{4}
$$
Projection to fewer trits discards the corresponding first
returns, by the inverse numerator identity. In particular
these densities are consistent. Retaining the ball
$3^s\mathbb Z_3$ at precision $n+s$ amounts to restricting
the numerator to $3^s a$ with $a$ odd, giving total probability
$3^{-s}$. Division by $3^s$ and multiplication by $4^s$ after
this restriction yields the conditional density
$$
 D_{s,n}(t)=\sum_z F_{z,n}(2^{-d_s(z)}t),\qquad
 d_s(z)=2s-G_s(z).                                             \tag{5}
$$
Indeed the input is now $a/3^n$ and the terminal after the
extra returns is $S^s z$. In particular $D_{s,n}$ has mass
$3^{-b}$ on $3^b\mathbb Z_3$ for $0\le b\le n$.

At $n=m$, (5) is exactly the histogram in the second experiment.
For either experiment with initial denominator $3^{2m}$ we
have $b_s=2^{d_s(z)} b_0$ for $z=S^{2m}u$. In the finite list
there are $(3^{2m}-1)/2$ choices. After $m$ returns its site
law is bounded by a fixed multiple of $P_m$, by domination at
the start. The difference from $P_m$ in summed absolute mass
is $o(1)$. Indeed approximate $\mathbf1_{(1,2)}$ in real first
norm by continuous probability densities of bounded variation
supported on $[1,2]$. The initial grid error tends to the real
error by Riemann sums and $3^{2m}/(3^{2m}-1)\to1$. Apply
L13786 with $q=3^m$ and contract the initial error. The last
$m$ returns determine $z$ and $b_0$ from this site. Writing
$L_s$ for the finite list density, we have
$$
 L_s\ll D_{s,m},\qquad
 \sup_{s\ge0}\|L_s-D_{s,m}\|_1=o(1).                           \tag{6}
$$
Here and below the first norm error also holds summed over
the root labels before they are pooled, by pushforward.

On a hit $d_s(z)$ stabilizes since $g(1)=2$. On any positive
odd integer $-\log_2 z\le d_s(z)\le s$, by multiplying the
return identities and using $3x+1\le4x$. On a miss use
$3x+1\le(10/3)x$, since each site is at least three. Then
$$
 d_{4r}(z)-d_r(z)\ge(4\delta-1)r-\log_2 z,\qquad
 \delta=2-\log_2(10/3)>1/4
$$
where $(10/3)^4<2^7$. Thus for fixed missed $z$ this difference
is eventually positive and $O_z(r)$. If $3^k\nmid a$ with
fixed $k\le m$, equality of the two residues requires divisibility
of the difference by $2\cdot3^{m-k}$. Indeed two has order
$2\cdot3^{l-1}$ modulo $3^l$ for $l\ge1$, since $v_3(4-1)=1$
and each cubing raises that valuation by one. This divisibility
is impossible eventually for $r=o(3^m)$. The **unconditional**
fraction with $3^k\mid a$ tends to $3^{-k}$ by counting in
the list or by the exact grid law. Truncate to finitely many
roots, use convergence of their probabilities to $w_z$, then
remove the root cutoff and let $k$ grow. This proves (1).

## 2. Duration and concentration

For $v$ sampled from $P_n$,
$$
                  \mathbb E(G_n(v)-2n)^2\ll n.                 \tag{7}
$$
Each class modulo $2^n$ has mass $O(2^{-n})$ by the quadratic
bound on $f$ summed on a progression of step $2^n/3^n$.
The first $n$ shortcut parities determine and are determined
by those low bits. Flipping bit $i$ keeps the first $i$ parities
and changes the next one, by the odd numerator of the slope.
Hence the law through $n$ bits is bounded by a constant times
fair parities with initial one. For $l=\lfloor n/4\rfloor$,
$n\ge4$, this bounds the contribution on $G_l<n$ to the
centered second moment by $O(n)$, since fair gaps have law
$2^{-g}$ on $g\ge1$, mean two and variance two. The remaining
event has exponentially small probability by the binomial tail.
Its cost is negligible by Cauchy-Schwarz, since
$$
 G_n\ll n^2+\log(2+v)
$$
by multiplying the return formulas with $S^i v\ge3^{i-n}$,
and all fixed moments of $\log(2+v)$ are bounded uniformly.
Restart at law $P_{n-l}$ and sum the second norms of these
blocks over geometrically decreasing depths. The last at
most three returns have bounded second moments. This proves
(7), also by domination for the uniform grid of odd numerators
in $(0,2\cdot3^n)$. Call this shorter grid canonical.

For integer shifts $|h_z|\le A+\log_2 z$ put
$D(t)=\sum_z F_{z,n}(2^{-h_z}t)$. Then for fixed integers $q\ge2$
$$
                  \int D^q\,d\lambda
                 \ll_q (1+\sqrt n+A)^{q-1}.                    \tag{8}
$$
In (7) one obtains the absolute moment of order $q-1$ bounded
by $O_q(n^{(q-1)/2})$ by the same argument. For the fair sum
expand an even centered moment of order at least $q-1$.
Each index used must occur at least twice. The discarded
event still has exponentially small cost.

Group (4) by $k=G_n(v)-h_z$. At fixed $t,k$ there is just one
numerator residue $-2^k t$, and the possible $v$ are spaced
by two. Each determines its own root. Hence the contribution
$A_k(t)$ is bounded absolutely. At least half a large sum
$D=\sum_k A_k$ lies outside $|k-2n|\le cD$ for a small
absolute $c>0$. Thus $D^q$ is bounded by a constant times
$\sum_k (1+|k-2n|^{q-1})A_k$. Integrate and use the moment
bound and $\sum_z w_z(\log_2 z)^{q-1}<\infty$. The identical
argument works for unshifted canonical counts in place of
(4), with unit weights on the canonical grid.

## 3. Lists at one address

Let $c_n(a)$ be the canonical point whose numerator is
congruent to $a\bmod 3^n$. For $b$ uniform modulo $3^n$
and integer delay $d$,
write
$$
 V_n(b,d)=c_n(-2^{-d}b),\quad
 R_n(b,d)=(C_n,X_n)=(d+G_n(V_n)-2n,\ S^n V_n).
$$
We need the adjacent estimate
$$
           \Pr(R_n(b,d)\ne R_n(b,d+1))\ll n^{-1/2}.             \tag{9}
$$
We use the upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
On $l$ fair bits of $X$, two paths from $X,3^a X+I$ with
initial counts $0,a$, $a\ge0$, $I$ integral, fail to coincide
in both site and count after $l$ steps with probability
$$
       \ll (1+a+\sqrt{\ln(2+|I|/(1+3^a))})/\sqrt l.             \tag{10}
$$
This applies to odd-denominator rationals as the parities
are fixed by those bits and the slopes agree at equal counts.
One can therefore test any sufficiently large integer lifts.

Indeed $V_n(b,d)=2V_n(b,d+1)+c$ with $c\in\{1,-1,-3\}$.
The earlier path takes one odd step, giving the pair in
(10) with $a=1$, bounded intercept and $X=V_n(b,d+1)$.
On each interval of constant $c$, count complete periods
of $2^{l-1}$ consecutive odd numerators with $l=\lfloor n/3\rfloor$.
The odd bit costs at most a factor two and the remainder
costs $O(2^l3^{-n})$. A merger by then forces (9) since
neither path has finished $n$ returns. The same proof
with $a=0$ compares a canonical $v$ with $v+2j$ for any
fixed nonnegative integer $j$ and gives failure $O_j(n^{-1/2})$.

For $u_k=c_n(-2^kt)$ set
$$
 I_k^z(t)=\mathbf1_{\{G_n(u_k)=k,\ S^n u_k=z\}},\qquad
 N_{z,n}(t)=\sum_k I_k^z(t).
$$
The change $b=2^k t$ and summation over $k,z$ give
$$
 \int\sum_{k,z}|I_k^z-I_{k+1}^z|\,d\lambda\ll n^{-1/2},
 \qquad \sum_z\lambda\{N_{z,n}>0\}\ll n^{-1/2}.                 \tag{11}
$$
In the first sum the two tests become tests for the same
specified record $(k-2n,z)$ at delays zero and $-1$.
After summing, their difference costs twice the failure
probability in (9). Each nonempty finite list has at least
two changes.

We also have
$$
                   \sum_z\|F_{z,n}-N_{z,n}\|_1=o(1).            \tag{12}
$$
Write every term in (4) as a lift $u_k+2j$ at its duration
$k$. Replacing the test on each lift by $I_k^z$ costs $o(1)$
in summed first norm. For fixed $j$ use the translate estimate
after changing variables to $b=2^k t$ and summing the two
possible records. For the tail sum $O((1+j)^{-2})$ over $j$
since each input contributes at only one duration and root.
This leaves weight $W(u_k)=\sum_{j\ge0}2f(u_k+2j)$.

Let $D_0$ take $u_k$ to $u_{k+1}$, a permutation independent
of $k$. In coordinate $(v-1)/2\bmod1$ it is doubling since
$D_0v-2v$ is odd. Reindex $k$ and use (11) to replace $W$
by $l^{-1}\sum_{0\le i<l}W\circ D_0^i$ at cost $O(l/\sqrt n)$.
The remaining error is bounded by the mean absolute deviation
of this average from one on the canonical grid, by summing
over $k,z$ after the same change of variable. For fixed $l$
it tends to the continuous uniform average on $(0,2)$.
Indeed $W$ is bounded and left continuous by uniform
convergence, hence Riemann integrable. At points of oscillation
at least $\epsilon$ the left intervals of oscillation less
than $\epsilon$ are disjoint, so such points are countable.
The doubling map adds only finitely many cuts at fixed $l$.
Since $W$ has uniform mean one, the limiting deviation tends
to zero as $l$ grows, by approximating in second norm by
trigonometric polynomials and using orthogonality of successive
doubles of each nonzero frequency. This proves (12).

## 4. A pair of clocks given the remaining trits

We give the grid limit needed to keep exact endings. Use $n$
as the large scale, $p\le n$ for the remaining depth, and
$l\le p/16$ for a block, with $l/n\to q>0$. Start two
paths from $V_p(b,d_i)$, $i=1,2$, with $d_i/\sqrt n\to x_i$
and $b$ uniform modulo $3^p$. Define
$$
                 d_i'=d_i+G_l(V_p(b,d_i))-2l.
$$
For each fixed rectangle with sides parallel to the axes,
the conditional probability that $(d_1',d_2')/\sqrt n$ lies
in it, given $b\bmod3^{p-l}$, tends in second norm to the
probability for two Brownian motions at time $q$ from
$x_1,x_2$, each of variance rate two, independent until
meeting and moving together afterwards.

### Two copies and the available bits

It suffices to prove convergence for two copies independent
given the retained residue, to independent limiting pairs.
For the conditional probability $p_E$ of a rectangle, this
gives convergence of both $\mathbb E p_E$ and $\mathbb E p_E^2$,
since the rectangle boundary is null for the normal marginals.

Subtract the smaller delay from both and absorb its power of
two in $b$, permuting the conditioning classes. The delays
are now $0,L$ with $L=O(\sqrt l)$. If $V$ is the earlier
input, take the other copy's earlier input to be
$$
          \widetilde V=V+2z/3^l-2j\in(0,2)
$$
for $z$ independent uniform modulo $3^l$, represented in
$[0,3^l)$. This enumerates the entire conditional class
once. For $L>0$ the later input is $(V+c)/2^L$ with $c$
the integer satisfying
$$
            V+c\equiv2^L\bmod2^{L+1},\qquad
            -V<c<2^{L+1}-V .
$$
Thus $c$ is fixed by the low $L+1$ bits and which side of
one contains $V$. The same applies in the copy. At $L=0$
take $c=0$.

For each $z$ split the interval for $V$ at changes of $j$
and at either input equalling one. Discard those ties at
cost $O(3^{-p})$. In each remaining interval replace the
first $H=\lceil2l+l^{4/5}\rceil+3$ bits of $V$ by fair bits
with initial bit one. Keeping interval masses, the summed
error is $O(2^H3^{-p})$ by counting residues of consecutive
odd numerators on a bounded number of intervals. We can
normalize after the omission. In particular any specified
class of $z\bmod3^D$, $D\le l$, has probability at most
$2\cdot3^{-D}$.

In this experiment let $J_i(v)$ count the odd departures
by global date $v$ on each of the four paths, counting only
steps after its start. For $v\ge v_0=L+1$ the processes
$$
                         A_i(v)=v-2J_i(v)
$$
have conditionally fair unit increments in the common
filtration of $z$, the interval and the first $v$ bits of
$V$. The current affine slope in $V$ is $3^{J_i(v)}2^{-v}$,
so each parity is the next bit or its complement according
to the past. Marginally each path has fair parities after
its fixed first one, also on the earlier segment by the
same slope calculation. At $v_0$ the $A_i$ equal their
delays up to $o_{\Pr}(\sqrt l)$.

With probability tending to one, uniformly through $H$, the
counts differ from half their respective elapsed times by
at most $l^{14/25}$, and each real affine value is at most
$l^{10}$. For counts use binomial tails. For the affine
values run each prescribed word from two, an upper bound
for all real inputs in its interval, including the delayed
inputs. After the initial bit the expected increase per step
is $1/4$. Sum Markov bounds over the dates. In this argument
the bits choose the word, and the real coordinate can be any
point of the chosen interval. It cancels in the intercepts
below.

### Conditional covariances

Two increments have conditional product $+1$ or $-1$
according as the two parities agree or disagree. We show
that the number of disagreements differs from half the
elapsed steps by $o_{\Pr}(l)$ uniformly through $2l$,
for each pair from different copies. Within a copy use
this estimate only until its absolute count gap first
falls to $l^{3/10}$ or less, starting at $v_0$.

Here are details for both comparisons. At a deterministic
block start $l^{4/5}\le v\le2l-l^{9/10}$ order the two
counts $J_A\ge J_B$, breaking ties by index, and write
$g=J_A-J_B\le l^{3/5}$ on the good bounds above. With
$Y_A,Y_B$ the current sites,
$$
                         Y_A=3^gY_B+I/3^D .
$$
For paths in one copy take $D=0$. For different copies
take $D=l-J_A\ge l^{9/10}/4$ on those bounds. The common
slope cancels, leaving only powers of two in the denominator
after multiplication by $3^D$. Integrality at two removes
those powers, so $I$ is integral and fixed by the past.
In the latter case
$$
                   I\equiv\pm 2^{1-v}z\bmod3^D ,
$$
since the only remaining term with ternary denominator is
from the shift $2z/3^l$. For fixed counts and orientation
the joint probability of these data and any one residue
of $I$ is at most $2\cdot3^{-D}$. The real bounds give
$|I|/3^D\le2l^{10}3^{l^{3/5}}$.

Within one copy only consider $g>l^{3/10}$. Here one
residue of $I\bmod 3^g$ costs $O(l^{10}3^{-g})$ jointly
with fixed counts, orientation and the good bounds at this
date. In fact modulo $3^g$ the intercept is the affine
offset of path $A$ alone. The initial translation for
a delayed path is integral before division by $2^L$
and contributes a multiple of $3^{J_A}$ after clearing
powers of two. The offset of path $B$ has the factor
$3^g$. If $a$ is the elapsed length of path $A$, its
offset times $2^a$ is in $[0,2^a l^{10}]$ and lies in
one specified residue. At fixed count this integer
determines the parity word. Its terms are
$2^i3^{\#\text{ later ones}}$ over the one positions
$i$ counted from zero. Recover the first position by
valuation at two, subtract its term and repeat. Each word
has probability at most $2^{1-a}$. This gives the asserted
bound since $a\ge l^{4/5}-L$ and $g\le l^{3/5}$. Here
$|I|/3^g\le2l^{10}$.

Between copies put $M=3^D$,
$k=\lceil l^{3/4}\rceil$. In the comparison within one
copy put $M=3^g$, $k=\lceil l^{1/4}\rceil$. Fix also
$\lfloor I/M\rfloor$. Conditional on the past, $Y_B$
has fresh uniform low $k$ bits. Consequently to bound the
joint probability of the fixed data and a bad following
block, sum the conditional probabilities under the
individual intercept bounds just proved. This costs
$O(l^{10})$ times the average for $I$ uniform on $M$
consecutive integers and independent of the low bits.
Restrict good bounds only through the block start.
The residue of $I/3^D$ modulo $2^k$ is then within
$2^k/M$ in total variation of uniform. For uniform residues
the two sites have independent uniform low bits, hence
independent parity words. A disagreement fraction differing
from $1/2$ by more than fixed $\epsilon>0$ has probability
at most
$$
                  2\exp(-2\epsilon^2 k)+2^k/M .
$$
The number of choices including the dates is polynomial in
$l$ within a copy, and bounded by a polynomial times
$3^{l^{3/5}}$ between copies. Both sums tend to zero.
Tile the indicated interval with the respective blocks.
Discarding its end segments in $[v_0,2l]$ and one partial
block costs $o(l)$. This proves the covariance estimates,
also at the stop within a copy.

### The limit and the change to return dates

At a stop within a copy the two sites have an integral
intercept with $|I|/(1+3^g)\le2l^{10}$ outside an event
of probability $o(1)$. Given the past, use (10) on
$\lceil l^{7/10}\rceil$ fresh bits, which fit inside $H$
even for a stop at $2l$. The probability of failing to
merge is $O((1+l^{3/10}+\sqrt{\ln l})l^{-7/20})=o(1)$.
For coinciding limiting starting positions instead take
the stop to be $v_0$. The gap there is $o_{\Pr}(\sqrt l)$,
so (10) on any fixed positive fraction of $l$ steps gives
merger in $o_{\Pr}(l)$ steps. In both cases the bound
uses only the intercept and gap available at the stop.

For each pair replace the second coordinate's increments
after its stop by fresh independent signs. The four modified
paths, with time divided by $n$ and space by $\sqrt n$,
converge through $2l$ to independent standard Brownian
motions with the indicated initial delays on this scale.
Indeed the preceding estimates give cumulative conditional
covariances divided by $n$ tending uniformly in probability
to elapsed scaled time on the diagonal and zero off it.
For clarity, on each fixed time interval test the increments
by a fixed linear combination divided by $\sqrt n$. Its
one-step conditional characteristic function is one minus
half the conditional second moment plus $O(n^{-3/2})$.
The product of these predictable factors over finitely
many consecutive intervals, allowing a different combination
on each, converges to the Gaussian characteristic function.
The exponential of the imaginary sum divided by that product
is a martingale of mean one and bounded modulus, since every
factor has modulus at least $1-O(1/n)$. This proves the
finite-dimensional limits. The fourth moment of a coordinate
increment over $k$ steps is $O(k^2)$ by its fair signs, giving
tightness by linear interpolation and the fourth moment
criterion. Keep the initial values constant through $v_0/n$.

For distinct limiting starts the stop is the first approach
of the modified pair to within $2l^{3/10}/\sqrt n$.
In the limit this is first contact, since a Brownian
difference crosses immediately on hitting zero and the
hitting time has no atom at a fixed positive time.
Consequently making the second path follow the first from
the stop gives the coalescing Brownian limit, independently
for the two copies. The actual paths differ from this
construction by $o_{\Pr}(1)$ on the scaled interval, by
the small gap at stopping, tightness of each true path and
the merger estimate. For equal limiting starts the same
conclusion follows from the stop at $v_0$.

Finally if $a_i$ is a delay and $h_i$ the duration of the
$l$ returns, then $a_i+h_i$ lies within $l^{7/10}$ of
$2l$ with probability tending to one by binomial tails.
Over this window increments of $J_i$ relative to $2l$
differ from half the signed time increments by at most
$l^{2/5}$ with probability tending to one, again by
binomial tails and a union bound. Since $J_i(a_i+h_i)=l$,
$$
                    a_i+h_i-2l=A_i(2l)+o_{\Pr}(\sqrt n).
$$
The scaled time is $2q$, giving variance rate two in
return units. Restoring the common delay proves the stated
conditional limit.

## 5. Exact record comparison

For a block as in Section 4 put $b'=4^{-l}b$. After $l$
returns each new numerator at denominator $3^{p-l}$ is
congruent to $-2^{-d_i'}b'$ modulo $3^{p-l}$ by inversion.
The new site differs from $V_{p-l}(b',d_i')$ by a
nonnegative even integer. Replacing it by this canonical
point preserves the final record with probability $1-o(1)$.
Indeed its unconditional marginal law is dominated by a
constant times $P_{p-l}$, since we began with a uniform
canonical input. Truncate to a fixed bounded real interval
at arbitrarily small cost. On each of the finitely many
possible translates, each grid point has mass $O(3^{-(p-l)})$,
so the fixed translate comparison following (10) applies.
This estimate precedes any conditioning on $d_i'$. With
the replacement the record is exactly $R_{p-l}(b',d_i')$.

Consider a function of the final pair of records bounded
by one in absolute value. To estimate its expectation
we can instead sample the Brownian transition of Section 4
for time $l/n$ from $(d_1,d_2)/\sqrt n$, round the positions
times $\sqrt n$ to the nearest integers and use a fresh
uniform independent $b'$ on the remaining grid. The cost
in expectation is $o(1)$, even for varying tests. To see
this truncate the scaled positions to a large square and
divide it into fixed rectangles of side at most $\epsilon$.
In each rectangle evaluate the test at one representative
integer pair after scaling and rounding. This test depends
only on $b'$ in the rectangle, so the conditional limit
gives error $o(1)$ at fixed partition. The Brownian law
varies continuously in starting points and positive time
by the same crossing argument, including immediate contact
when the limiting starts agree.

For the error within a rectangle, the test can change
only if some adjacent records on the remaining grid differ
in one of its two index intervals enlarged by two. This
event $E$ depends on $b'$ alone and by (9) has probability
$O((1+\epsilon\sqrt n)/\sqrt{p-l})$. For the actual pair
the probability of both $E$ and rectangle membership is
$\Pr(E)$ times the limiting rectangle probability plus
$o(1)$ by the conditional limit. This product also bounds
the replacement error up to the factor two for the test.
Sum with these rectangle probabilities **before** decreasing
$\epsilon$ and removing the truncation. Since $p-l\gg n$
this proves the replacement. By subsequences it is uniform
over scaled starting positions in compact sets.

Now start with delays $0,d$ at depth $n$, where
$d/\sqrt n\to u$. Fix $0<\eta<1/2$ and leave
$p_0=\lfloor\eta n\rfloor$ returns. Split the other returns
into a fixed number of nearly equal blocks, choosing enough
blocks that each length is at most one sixteenth of its
starting depth. At each replacement the next base is
uniform and independent of the rounded positions.
Tightness on this finite list permits compact truncation.
The continuity just proved and the Markov property of
coalescing motions give weak convergence of the scaled delays
at the cut to the pair at time $1-\eta$ from $(0,u)$.
For exact terminal tests we may use this limiting pair
rounded once, since both cut laws have independent bases
and the same rectangle argument now needs only weak
convergence of the positions.

Let $x,y$ be fixed positive odd integers, $h=h_n=o(\sqrt n)$
integral, and define
$$
 p_n(d)=\Pr\big(X_n(b,0)=x,\ X_n(b,d)=y,\
                      C_n(b,0)-C_n(b,d)=h\big).
$$
On Brownian coincidence the two rounded delays agree exactly,
so the event requires $x=y$ and $h=0$. Then the probability
of root $x$ on the fresh remaining grid is $w_x+o(1)$,
independently of the common delay, by (12).
Among motions still distinct, separation at most $\delta$
has probability $O(\delta)$ by the unrestricted Gaussian
difference of variance $4(1-\eta)$. At larger separation,
since $h=o(\sqrt n)$, attaining the required difference
takes a correction of at least $\delta\sqrt n/3$ in one
remaining duration, costing $O(\eta/\delta^2)$ by (7).
Take $\delta=\eta^{1/3}$ and let $\eta$ decrease to zero.
Reflection for the difference of variance rate four gives,
with $Z$ standard normal,
$$
 p_n(d)-\mathbf1_{\{x=y,\ h=0\}} w_x\Pr(|2Z|\ge |u|)
                         \longrightarrow 0 .                  \tag{13}
$$
This distinguishes exact agreement from a nonzero difference
even if the difference is one.

Expanding the counts at durations $k,k'$ and changing variables
to $b=2^k t$, $d=k-k'-h$, gives
$$
           \int N_{x,n}(t)N_{y,n}(2^h t)\,d\lambda(t)
                      =\sum_{d\in\mathbb Z}p_n(d).              \tag{14}
$$
The first input fixes $k$ and the second has duration
$k-d-h$ precisely on the required clock event. For
$|d|>2|h|$ one centered duration must have magnitude
at least $|d|/4$. Thus (7) bounds $p_n(d)$ by a constant
times $(1+|d|/\sqrt n)^{-2}$ for all $d$ at large $n$.
Integrate (13) on intervals of length $1/\sqrt n$ by
dominated convergence, separating the cases $h=0$ and
$h\ne0$ if necessary. The integral of the Gaussian tail
in (13) over $u$ is $4\mathbb E|Z|=K$. Hence (14) divided
by $\sqrt n$ equals
$$
                K w_x\mathbf1_{\{x=y,\ h=0\}}+o(1).            \tag{15}
$$
The same formula holds for $F$ in place of $N$. Indeed
(8) and (12) give second norm error $o(n^{1/4})$ by
$\|g\|_2\le\|g\|_1^{1/4}\|g\|_3^{3/4}$, while both
second norms are $O(n^{1/4})$.

## 6. Pooling the roots

At $s=r,4r$ use (8) with $A=4r$, $n=m$. The cubic integrals
are $O(m)$ for $D_{s,m}$ and by (6) for $L_s$. Thus (6)
costs $o(m^{1/4})$ in second norm. In (5) truncating to
a finite set of roots costs at most a constant times
$m^{1/4}$ times the fourth root of the omitted weight
by the same interpolation.

At fixed roots all differences of the shifts are $o(\sqrt m)$.
Apply (15) termwise after truncation. On a square the only
surviving pairs have equal roots. In the cross product
we need also $d_r(z)=d_{4r}(z)$, which holds eventually
exactly for the fixed roots reaching one by Section 1.
Removing the truncation proves both product limits.

For $x\ne y$ or $h\ne0$ the integral of the smaller of the
two counts in (14) is $o(1)$, by Cauchy-Schwarz on the
first support using (11) and (15). This transfers by (12)
to the two $F$ densities. The minimum of two finite sums
of nonnegative terms is bounded above by the sum of the
pairwise minima. Thus truncation and removal of tails in
first norm give the upper bound $P+o(1)$ for common mass.
Both laws in (5) contain the subdensity
$$
                B_{r,m}(t)=
        \sum_{S^r z=1} F_{z,m}(2^{-d_r(z)}t).
$$
It has mass tending to $P$ and is exactly the part from
terminal one when restricting the original depth $m+r$
to $3^r\mathbb Z_3$ and normalizing. Therefore
$$
           \|\min(L_r,L_{4r})-B_{r,m}\|_1\to0
$$
for both experiments by (6). The integral of the minimum
is the greatest possible probability of equality, since
one can match this mass cell by cell and the remaining
masses have disjoint supports. This completes (2).

## 7. One change of coordinates at all precisions

Take $j=j(m)$ as in the statement and let $b=\lfloor r/2\rfloor$.
Average a unit $q$ uniformly in $1+3^j\mathbb Z_3$.
For $v_3(t)=a<b$ the value $qt$ is uniform in
$t+3^{a+j}\mathbb Z_3$. Thus in the average of
$$
                     \int D_{r,m}(t)D_{4r,m}(qt)\,d\lambda(t)
$$
over these shells we can replace **both** functions on
each shell by their averages at precision $a+j$.
These averages are contractions in second norm from the
laws at precision $b+j<m$ by consistency of (5). Summing
over the disjoint shells and applying Cauchy-Schwarz and
(8) at that finer precision costs
$$
                   O(1+\sqrt{b+j}+r)=o(\sqrt m).
$$
On the remaining ball the first mass of each law is $3^{-b}$
and the cubic integral is $O(m)$. Interpolating gives a
product cost $O(3^{-b/2}\sqrt m)$, even under arbitrary
measure-preserving permutations within that ball. We can
choose $q\ne1$ with product $o(\sqrt m)$, since only its
residue modulo $3^m$ matters.

Choose $m_i$ increasing with $r_{i+1}>8r_i$ and $j_i$
strictly increasing, using subscripts for the corresponding
parameters and choices. Start with $r_1$ larger than the
prescribed fixed precision and $b_1\ge1$. Set
$$
 \Phi(t)=
 \begin{cases}
 q_i^{-1}t & 4r_i\le v_3(t)<4r_i+b_i\text{ for some }i,\\
 t & \text{otherwise}.
 \end{cases}
$$
This fixes zero and the units. Each shell maps onto itself
isometrically and different valuations already determine the
distance. Hence this is a bijective isometry, compatible at
every precision. For $t\ne0$ with $v_3(t)\ge r_i$ we have
$\Phi(t)/t\equiv1\bmod3^{j_i}$. This gives the limit at zero
and the prescribed agreement after division in (3).

For $s=r_i,4r_i$ and normalized valuation less than $b_i$,
(3) leaves the first record unchanged and rotates the
second by $q_i^{-1}$. Thus its density is evaluated at
$q_i t$ as required. The deeper parts still have the
negligible product bound above. The product conclusion
transfers to the finite list by (6) and interpolation,
since both induced maps on the normalized cells are
permutations. For the first law the union of the supports
in (11), rotated separately as in (5) and then recoded,
has volume $O(m_i^{-1/2})$ and carries all but $o(1)$
mass by (12) and (6). On this set the integral of the
minimum is at most the square root of the volume times
the square root of the product integral. It tends to zero.

Finally, division by any unit commutes with the recoding
because the rotation depends only on valuation. Thus each
raw quotient is replaced by its image under the same
$\Phi$. This preserves bin multisets within each shell,
including the zero cell, and preserves integrals of
functions of a density by Haar preservation. The raw
address in (3) is $-3^s2^{-G_{2m+s}(u)}a$ at the stated
precision, before normalization. An additional return
at one multiplies it by $3/4$. At valuation $4r_i-1$
the recoding fixes the input but rotates its image under
this branch by $q_i^{-1}\ne1$. Hence the exact branch
identity is lost.
