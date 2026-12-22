---
name: theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_proof
desc: |
  Sum the errors of dyadic smoothing by a rotation maximal
  inequality. At ratio 4/3 transfer persistence to every interval
  and use countably many strict first-arrival tests.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_proof

***

For [[theory/models_computation/tao_power_rate/L14141_simultaneous_geometric_orbit_sampling/_index|the sampling laws in L14141]]
use `lem_progression_rows` and `lem_persistence` of
`paper/parts/p02_two_starts/geometric_progressions.tex`.
Local labels refer to that file. Put $\theta=\log_2 3$,
$\gamma=1-\theta/2$. Every mark has a natural mean by
`landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
since its defect set is finite.

## 1. Average over a short range of multipliers

First take a binary mark with mean $p$ and integral $r,s$ with
$a=\log_2 q=r+s\theta>0$ and $D=r+2s\ne0$. Write
$$
 \mathcal A_N v_k=\frac1N\sum_{N\le k<\xi N}v_k,\qquad
 1\le\xi\le2,\qquad h(w)=f(\lfloor2^w\rfloor).
$$
It suffices to work at $t=2^\tau$, $-a\le\tau\le0$. This
change preserves null sets in both directions and multiplication
by $q$ shifts the indices one place. Write $F_b(u)=f(\lfloor2^bu\rfloor)$
on $[0,1)$ and $P_l$ for averaging on dyadic cells of length
$2^{-l}$. Define
$$
 h_j(w)=2^j\int_1^{1+2^{-j}}h(w+\log_2 y)\,dy,\qquad c=1/1000 .
$$

Choose the power of two $J$ in $[\sqrt N,2\sqrt N)$. Since
$J/2\asymp\sqrt N$, `lem_progression_rows` bounds the second
norm of $(1-P_{J/2})\mathcal A_N F_{ak+1}$ by $O(N^{-c})$
uniformly in $\xi$. The lemma uses $2a=2\gamma r+D\theta$
to compare rows two indices apart with shifts by $D\theta$.
Evaluate the average at $2^{\tau-1}$ and at $2^{\tau-1}y$
in the integral for $h_J$. Both arguments stay in a fixed
compact subinterval of $(0,1)$ for large $N$, with bounded
inverse Jacobians. They meet different projection cells only
within $O(2^{-J})$ of a boundary, on a set of measure
$O(2^{-J/2})$. Boundedness and averaging in $y$ therefore give
`geometric_progressions_local`,
$$
 \|\mathcal A_N(h-h_J)(ak+\tau)\|_{L^2[-a,0]}\ll N^{-c}.
$$

## 2. Remove the smoothing

For a large dyadic $j$ put $R=j^{1/0.99}\ge8j$ and
$g_j=h_{2j}-h_j$. The estimate `geometric_progressions_band`
gives $\|g_j\|_{L^2(R-1,R]}\ll j^{-c}$. Indeed each average
uses $F_{R+1}$ starting at $u=2^{w-R-1}\in[1/4,1/2]$.
The $P_{j/2}$ part cancels except near cell ends and the
residual after $P_{4j}$ costs $O(2^{-2j})$ by cancellation
on full cells of an interval of length at least $u2^{-2j}$.
For the middle part Jensen's inequality and the bounded change
of variable give a squared norm bounded by a constant times
$$
 \operatorname{Var}(P_{4j}F_{R+1})-\operatorname{Var}(P_{j/2}F_{R+1})
 \ll \sqrt{j/R}+j^{-0.005}\ll j^{-2c}.
$$
Here `tracks_short_prefixes` in
`paper/parts/p02_two_starts/several_tracks.tex` applies at
$j/2,j,2j$, all at most $(R+1)/4$.

For $w>R$ both real intervals giving $h_j,h_{2j}$ have log
length at least $w-2j\ge w/2$. The one-track case of
`tracks_restart_labels` in that file applies to the fixed
binary mark by `tracks_labels_and_marks`. Hence
$$
 g_j(w)=\tfrac12(g_j(w-1)+g_j(w+\theta-1))+O(w^{-3}).
$$
Iterate the two fair steps to the first height at most $R$.
The drift is $-\gamma$, so the stop is finite almost surely
and ends in $(R-1,R]$. By `walk_averaging` (a) in the landing
law file the expected visits per unit interval are bounded
uniformly. Thus the total error is $O(R^{-2})$, first capping
the stop and then using bounded convergence.

Extend $|g_j|$ from $(R-1,R]$ periodically with period one as
$G_j$. Suppose $R\le aN/2$ and start at $ak+\tau$ for
$N\le k<2N$. The stop takes $n\gg N$ steps since the largest
drop is one. The chance of exceeding a sufficiently large fixed
multiple of $N$ is $O(e^{-c'N})$ by the binomial tail bound.
For $u$ upward steps write $m=sk+u$. The final height is
$$
 \tau+m\theta+rk-n,\qquad |m|\ll N
$$
on the retained paths. For fixed $m,\tau$ the unit stopping
interval determines the integer $n-rk$. At each $k$ the stop
probability for these data is at most the unrestricted binomial
mass for $u=m-sk$ successes in $n$ trials. By `lem_binomial_estimates`
in `paper/parts/p07_machinery/probability_and_analysis.tex` it is
$$
 \ll N^{-1/2}\exp(-c'(2u-n)^2/N)
$$
for some $c'>0$, using the tail estimate outside the central
range. As $k$ varies, $2u-n$ has slope $-D\ne0$. Summing the
Gaussian bound over $k$ thus costs $O(1)$ per $m$.

It follows that $\mathcal A_N |g_j(ak+\tau)|$ is bounded by
a constant times the sum of $R^{-2}$, $e^{-c'N}$ and the
two maximal initial averages of $G_j$ for rotations by
$\theta$ and $-\theta$ modulo one. Indeed the sum over
$|m|\ll N$ has weight $O(1/N)$ per term. These rotations
preserve uniform measure, and $G_j$ is nonnegative and square
integrable. Hopf's maximal inequality, proved in
`lem_rotation_maximal`, bounds each maximal function in
second norm on a period by $2\|G_j\|_2\ll j^{-c}$.

Take $N$ dyadic. For each rational $\xi$ the squared errors in
§1 are summable in $N$, so the error tends to zero almost
everywhere. Telescope from $h_J$ down to $h_{j_0}$ with $j_0$
a fixed large power of two. All intervening
$R$ are $o(N)$. The maximal bounds and $R^{-2}$ are summable
in first norm over dyadic $j$, hence summable almost everywhere.
The exponential errors together tend to zero. For fixed $j_0$
the average $h_{j_0}(w)$ tends to $p$ by natural means at both
ends of its interval. Let $j_0$ increase to conclude
$\mathcal A_N h(ak+\tau)\to(\xi-1)p$ almost everywhere.
A countable intersection and finite rational meshes give this
uniformly in $\xi$ by boundedness. Summing completed dyadic
blocks and the last partial block gives convergence at all
lengths, since the block errors $o(2^l)$ sum to $o(N)$.

For rational $r,s$ split the indices modulo a common positive
denominator $d$. Each class has ratio $q^d$ with integral
exponents, nonzero $dD$, and a fixed dilation of $t$.
All $d$ classes have limiting mean $p$ on the intersection of
their full-measure sets, so the full average does too. For a bounded
real mark, partition its range on the positive integers into
finitely many short intervals. Their indicators are binary
marks with the same allowed defects, extended by zero. A
linear combination with one representative value per interval
approximates the mark uniformly. Intersect the full-measure
sets for a sequence of such approximations with error tending
to zero. Each error also bounds that in the natural mean.

## 3. Persistent blocks at ratio $4/3$

Put $q_0=4/3$, $x_k(t)=\lfloor tq_0^k\rfloor$. First take any
fixed binary mark $g$ with $p_g=d(g)>0$ and let $A_N$ be its
mean on $x_1(t),\ldots,x_N(t)$. Fix $0<\epsilon<1$ and an
integer $C>1/\epsilon$. By `lem_persistence` at
$n=\lceil N/C\rceil$, on $[0,1)$ the lower limiting probability
of all ones on $n\le k\le Cn$ is at least $c_1p_g/C$ for an
absolute $c_1>0$. These indices include $n$ through $N$, so
$A_N\ge1-(n-1)/N>1-1/C$ on that event.

For the transfer in `prop_local_extremes` take a Lipschitz
function $\psi$ equal to zero through $1-\epsilon$ and one
from $1-1/C$, linear in between. Set
$R_N(x)=\int_0^x\psi(A_N(t))\,dt$. Dilation by $q_0$ shifts
one index. For fixed $x>0$ apply `lem_row_shifts` at
$v=k\log_2 q_0+\log_2 x$ with shift $\theta$. On $[0,x)$
the mean absolute change in the $k$-th observation under
dilation by three is $O_{x,g}(k^{-1/2})$. Thus
$R_N(ux)-uR_N(x)\to0$ for $u=q_0,3$.
Every subsequence admits a locally uniformly convergent
subsequence by the common Lipschitz bound and $R_N(0)=0$.
For a limit $R$, the continuous function $R(x)/x$ is invariant
under both dilations. Their logarithms have irrational ratio by
unique factorization, so their integer span is dense and
$R(x)=xR(1)$. Consequently on each fixed bounded interval
$I\subset(0,\infty)$ of positive length the average of
$\psi(A_N)$ differs from $R_N(1)$ by $o(1)$. Hence
$$
 \liminf_N\frac{|\{t\in I:A_N(t)>1-\epsilon\}|}{|I|}
     \ge c_1p_g/C .
$$

For any fixed unbounded set of lengths every tail union of
these events has at least this relative measure in every $I$.
So does their decreasing intersection. Its complement has no
density point and is null by the Lebesgue density theorem
in `lem_probability_density` in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
Intersect over $\epsilon\downarrow0$ in a sequence. The upper
limit along those lengths is one almost everywhere.

## 4. One exceptional set

Use the strict arrivals of `lem_zero_variance_marks` and
`geometric_progressions_simultaneous`. For each positive
$y$ prime to three let $G_y$ consist of starts reaching $y$
at some time $H\ge0$ with $T^i x>y$ for $0\le i<H$.
Its indicator is invariant for $x>y$. Its mean exists by
`landing_law` (d) and is positive by `predecessor_density_bound`
(b) in the same file. Indeed for every real $X\ge y$ at least
$c_2 X/y$ starts in $(X/2,X]$ satisfy the stronger bound
$T^i x>2^{(H-i)/16}y$ before the visit, for an absolute $c_2>0$.
This applies also to even $y$.

Fix $\mathcal N$ as in the statement. Apply §3 to each such
indicator along $d\mathcal N$ for every integer $d\ge1$.
Intersect these countably many full-measure sets before
choosing $f$ or the sequence. Now fix $t$ there and choose
an allowed $f$ and $k_i\le di$ with integral $d\ge1$.
Choose $B$ above all defects of $f$. Both values $v=0,1$
occur on sets of positive density, so each occurs at some
$y>B$ prime to three. Indeed, apart from $O_B(1+\log X)$
integers through $X$, the odd part exceeds $B$. Halving to
that part preserves the mark, and an odd multiple of three
maps to a larger integer prime to three.

For this $y$, every start in $G_y$ has value $v$ since all
earlier sites exceed $B$. The first $N$ selected indices are
distinct and at most $dN$, so
$$
 |B_N-v|\le d\left(1-\frac1{dN}
             \sum_{k=1}^{dN}1_{G_y}(x_k(t))\right).
$$
The right side tends to zero along a subsequence of lengths
$N\in\mathcal N$ for each of the two choices of $v$. Since
$0\le B_N\le1$, these are the two claimed extremes.
