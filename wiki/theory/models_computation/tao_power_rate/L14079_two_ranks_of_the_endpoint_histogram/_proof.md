---
name: theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_proof
desc: |
  Count the sites on each escaping path. Keep the clock
  phase for uniform starts and truncate the first sites before
  counting contributions from cycles.
tags: []
sources: []
created: 2026-12-17T21:12:11Z
updated: 2026-12-17T21:12:11Z
---

# theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_proof

***

Use the [[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|notation of the statement]].
We first give the qualitative tests without constructing
any periodic profile.

## First sites

Put $D=\{h:2^{i/128}T^i h\ge h\text{ for all }i\ge0\}$.
Let $(Z,M)$ be the first site and date in $D$, and $\pi$ the
limiting site law for uniform initial intervals. By
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
the convergence is in total variation, so component invariance
gives $\pi(C)=d_C$. All components have positive density by
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at precision zero applied to an odd unit modulo three downstream.
One can reach such a site by removing powers of two and taking
one odd return.

Use first the harmonic sample. With
$G(m)=R^{-1}\phi((m-N)/R)$, L13817 (1) applied to $D$ gives
$$
 \Pr(Z=h,M=m)=\pi(h)G(m)+e(h,m),\quad
 \sum_h\left(\sum_m|e(h,m)|+R\sup_m|e(h,m)|\right)=o(1).        \tag{1}
$$
Here $D$ is sparse by Section 1 of the
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof|proof of L13817]],
and exact normalization changes the weights by a factor
$1+O(2^{-b})$.

Before $M$ no state repeats since every cycle has a minimum in
$D$. Thus a display of $y$ at $t<M$ is a first visit to
$D\cup\{y\}$ at $y$. For $y\notin D$ apply L13817 (1) to that
union, with zero subsequent delay. Uniformly in $y\notin D$ and $t$,
$$
 R\Pr(T^t X=y,M>t)=\pi_{\{y\}}(y)\phi((t-N)/R)+o(1),             \tag{2}
$$
where $\pi_{\{y\}}$ is the limiting first-site law for the union.
Its mass at $y$ tends to zero as $y\to\infty$. Indeed by L13817
proof (5) approximate uniformly by a restart through $2^H$.
Only finitely many sites are visited before $D$ at fixed $H$.
Then let $H$ increase. Sites in $D$ give zero on the left.
In particular at $z=+\infty$ the left side tends uniformly to
zero even on bounded sites.

## Counting on escaping paths

For each escaping component choose a representative $x_C$.
Write $l(h)=p-q$ if $T^p h=T^q x_C$. Nonrepetition makes
this independent of the witnessing $p,q$ for fixed $x_C$.
For $j\ge q$ the delay to
$T^j x_C$ from $h$ is $j+l(h)$.

For $M\le t$ retain a finite set $F$ of first sites with
$\pi(F^c)<\epsilon$. The discarded mass is at most
$\epsilon+o(1)$ by (1). Retained eventually periodic paths
occupy a finite set. The retained escaping paths in each
component lie on the chosen ray after finitely many steps.
Past these finite exceptions the retained contribution at
$T^j x_C$, multiplied by $R$, is uniformly
$$
      \pi(F\cap C)\phi((t-N-j)/R)+o_F(1).                     \tag{3}
$$
Indeed (1) applies at $m=t-j-l(h)$ and fixed shifts change
the Gaussian by $o(1)$. Take probabilities at negative dates
to be zero.

Count the indices in (3) above $v>0$ on a mesh of step $1/R$.
The upper end of the mesh tends to $z$ and each contributing
real interval is bounded with boundary of measure zero.
Finitely many exceptional sites cost $o(1)$ in the scaled
count. For $0<2\delta<v$, outside finitely many sites (2)
costs at most $\delta$ in scaled mass for large $b$. At most
$(\epsilon+o(1))R/\delta$ sites receive more than $\delta$
in scaled mass from discarded heads. Thus use the retained
count at $v$ below and at $v-2\delta$ above, with extra
upper error $\epsilon/\delta+o(1)$ after scaling. Exhaust
$F$ first, then let $\delta\downarrow0$. Only finitely many
components can contribute near $v$ since $\sum_C d_C=1$.
This proves the harmonic formula for $H_z$ even if infinitely
many cycles have unbounded periods.

For a fixed periodic site of period $p$ the harmonic mass
tends to $d_C\Phi(z)/p$, with $\Phi$ the normal distribution
function. Indeed each retained head in its basin has a
fixed first delay to that site. Sum (1) through $t$ minus this delay
in the appropriate residue class modulo $p$. The Gaussian sum
has mesh $p/R$, the error is summable, and the discarded
mass is arbitrarily small. Before $M$ use (2).
Every nonperiodic site has mass $O(1/R)$ uniformly by
(1),(2), since each head has at most one delay. At late
dates on nonperiodic sites the scaled supremum is at most
$\phi(0)\max_C d_C+o(1)$ over escaping components. Indeed
the finite transient pieces in the retained list have
bounded delays and the omitted heads cost $O(\epsilon)+o(1)$
in scaled supremum by (1). On a maximizing ray each of any
fixed number of sites at indices $t-N+O(1)$ attains this
limit by (3) and exhaustion.

## Short comparison for uniform samples

A single octave is dominated up to a constant by the harmonic
sample with the same $b$. For the initial interval use the
successive octaves with lower exponents $b-j$ and weights
$2^{-j}$ for $1\le j\le\lfloor b/2\rfloor$. The remaining
mass is exponentially small. For each fixed $j$ the limit $z$
is unchanged at the same date. Throughout the range the scales
are comparable, and if $z=+\infty$ the shifted dates remain
late uniformly since the centers only decrease.

Consequently all the uniform upper bounds on nonperiodic
sites just proved transfer up to constants, including the
late little-oh bound without escape. The same holds for the
pre-entrance bounds from (2). Without escape there are $o(R)$
sites above any fixed $v/R$ for either uniform law. For the
initial interval retain first a fixed number of octaves,
using the harmonic count at a smaller positive threshold for
each. The rest can affect at most $2^{-J}2R/v$ sites by more
than $v/(2R)$ after retaining $J$ octaves. Let $J$ grow.

For lower bounds the initial interval dominates a constant
multiple of the harmonic sample with exponent $b-2$. For
the octave double the starts at most $2^b$ from the harmonic
sample at $b-1$, leaving the others unchanged. Each start
in the octave has at most two preimages, so the resulting
law is dominated by a constant times the uniform octave law.
An old endpoint $y$ splits among itself and at most two
predecessors, since doubling a start delays it by one step.
Each new label receives from at most two old labels. Thus
$k$ sites above $v/R$ give at least $k/2$ sites above
$c v/R$ for an absolute $c>0$.

With escape the harmonic length tends to infinity as $v$
decreases to zero. Thus for either uniform law the scaled
growing rank is bounded below away from zero. It is bounded
above by $R/k$. With an extra cycle there are at least five
periodic sites since $1,2$ is the only cycle of length at most
two by direct substitution. Thus at least three sites have
masses bounded below away from zero, even after the octave
change. Without an extra cycle the third mass is at most
the largest nonperiodic mass. This proves all zero tests
and qualitative distinctions before calculating the exact
uniform limits.

## Keeping the clock phase

For the uniform law through $2^{b+a}$, $0\le a\le\theta$,
we prove
$$
 \Pr(Z=h,M=m)=G(m)K(h,m-b-a)+e_a(h,m),                        \tag{4}
$$
with error as in (1), uniformly in $a$. Each $K(h,\cdot)$
is continuous of period $\theta$, has mean $\pi(h)$ and is
bounded by a constant times $\pi(h)$.

Use L13817 proof (3) to (6). In the fair height walk let
$J_i$ count ones through $i$ steps, and put
$$
 \psi(u)=[0\le u<1]\Pr(i-\theta J_i>u\text{ for all }i\ge1).
$$
Use representatives in $[0,\theta)$ for circle arguments.
For real $H$ large let $Q_v(h,j)$ denote the first-site
and date law from uniform starts through $2^v$. Put
$$
 K_H(h,w)=\frac{\theta}{g}\sum_{j\ge0}
    \psi(u_j) Q_{H-u_j}(h,j),\qquad
 u_j=(H+w-j)\bmod\theta .
$$
Only $j\le128H$ occur by the tilted minimum bound. Also
$$
 \sum_j\sup_{0\le u<1} Q_{H-u}(h,j)
       \le 3\Pr_{\le2^H}(Z=h)                                  \tag{5}
$$
by enlarging each numerator and bounding the denominators below.

For fixed $H$, start the fair walk at $b+a$, stop at its
first height at most $H$ and restart with a uniform integer
through two to the power of that height. Add the stop date
to the new first date. At total date $N$, the resulting
masses times $R$ differ in summed absolute error over $h$
from $\phi(0)K_H(h,N-b-a)$ by $o_H(1)$ as $b\to\infty$.
Indeed for each fixed restart duration $j$ the stop date must
be $N-j$, so the undershoot is $u_j$. Apply L13817 proof (4)
and replace $\phi(-j/R)$ by $\phi(0)$. Varying $a$ covers
the entire circle.

Compare this experiment with one stopping first at $H'$,
$H+2\le H'\le 2H+2$. The exit height lies in $(H'-1,H']$.
By L13817 proof (3), replacing the actual restart there
by a fair continuation to $H$ and then an actual restart
costs $O_A(H^{-A})$ in total absolute error at that height
for every fixed $A>0$. This gives exactly the experiment
stopping at $H$. At first stop date $i$ the scaled probability
$R\Pr(\tau_{H'}=i)$ is bounded by an absolute constant for
all sufficiently large $b$ at fixed $H,H'$, by L13817 proof
(4). Sum the errors for $0\le N-i\le400H$. At $j=N-i>400H$
the direct restart contributes zero. The continued walk must
take at least $j-128H$ steps to cross $H$, costing
$O(\exp(-c j))$ by the binomial tail, since the initial
height excess is at most $H+2$ and the drift is $-g$.
Taking $b\to\infty$ gives
$$
 \sup_w\sum_h|K_{H'}(h,w)-K_H(h,w)|\ll_A H^{1-A}.
$$
For heights less than two apart compare both with twice the
smaller plus two. Summing over doubling intervals, including
one final partial interval, gives a uniform limit $K$ in
summed norm.

Integration on the circle gives mean $\pi(h)$ by L13817
proof (5), since the mean for $K_H$ uses density $\psi/g$
on $[0,1)$ for the undershoot. Bound (5) gives
$K(h,w)\le(3\theta/g)\pi(h)$. For continuity at any $w$
choose arbitrarily large real $H$ avoiding at $w$ all wraps and
discontinuities of the shifted $\psi$. There are only countably
many excluded heights since $\psi$ is monotone on $[0,1)$.
The remaining jumps from rounding the restart bounds have
total oscillation $O(H2^{-H})$ there, since a unit change of
each cutoff costs $O(2^{-H})$. Uniform approximation proves
continuity. By (5) and tightness of the first-site laws,
truncating to finitely many $h$ now gives
$\sum_h\sup_w|K_H(h,w)-K(h,w)|\to0$.

Finally in L13817 proof (6) take $H=N^{1/8}$, corresponding
to its $\epsilon=1/2$. Replacing $G(m-j)$ by $G(m)$ costs
$O(H/R)$ in the error norm of (1). Indeed for each shift
$j$ the Gaussian difference costs $O(j/R)$ by integration
of the derivative and the supremum bound, and (5) sums the
coefficients. The remaining expression is $G(m)K_H(h,m-b-a)$.
The summed suprema just proved allow replacement by $K$,
which proves (4).

For the octave use $K^*(h,w)=2K(h,w-1)-K(h,w)$ by subtraction.
It has the same means and is nonnegative. A strictly negative
value gives an open arc of negative values bounded away from
zero. Some $m=N+O(1)$ hits this arc uniformly in the starting
phase by irrational rotation and compactness, contradicting
(4) for the octave. For the initial interval use $K^*=K$.

## Exact counts and inversion

For each escaping component define
$$
      F_C(w)=\sum_{h\in C}K^*(h,w-l(h)).
$$
The series converges uniformly, has mean $d_C$, and
$\|F_C\|_\infty\ll d_C$. For harmonic samples use the
constant kernel $\pi(h)$ instead. Repeat the finite
truncation for (3). The retained mass at ray index $j$
times $R$ now equals
$$
 \phi((t-N-j)/R)
      \sum_{h\in F\cap C}K^*(h,t-j-b-l(h))+o_F(1).             \tag{6}
$$
On bounded ranges of the first coordinate the points
$((t-N-j)/R,t-j-b\bmod\theta)$ for $j\ge0$, counted with
weight $1/R$, tend to $du\,dw/\theta$ restricted to $u\le z$.
Indeed subdivide the first range into fixed intervals and
use equidistribution by irrational rotation uniformly in
the initial phase on each interval, then refine. Boundary
fragments of vanishing length cost $o(1)$. The equality set
at any positive threshold has area zero since for each $w$
there are at most two $u$ solving the Gaussian equality.
The Gaussian tails contribute no points at a fixed positive
threshold outside a sufficiently large compact interval.

The same discarded-mass comparison as for (3) therefore
proves the stated count formula. Only finitely many components
can contribute in a neighborhood of each $v>0$ since
$\|F_C\|_\infty\ll d_C$. The equality-set argument gives
continuity there, including tangencies. If there is escape,
$H_z$ tends to infinity at zero by any one positive profile.
If $0<v_1<v_2$ and $H_z(v_2)>0$, a positive measure of
phases exceeds the higher level somewhere with $u\le z$.
For each such phase the increasing Gaussian branch on
$(-\infty,\min(z,0)]$ contributes positive extra length at
$v_1$. Thus $H_z$ decreases strictly up to its zero range.
This includes $z=0$. Bracketing $\lambda$ by the counts
at thresholds on either side of the inverse proves convergence
of the scaled rank, including ties. Without escape every
positive threshold has limiting count zero.

For completeness, for a fixed periodic site of period $p$
sum (4) over the appropriate progression for each retained
first site as in the harmonic proof. Rotation by $p$ on the
circle of length $\theta$ is again irrational. The same
subdivision argument averages the kernel to $\pi(h)$ and
gives limiting mass $d_C\Phi(z)/p$ after exhaustion.
At $z=+\infty$ any fixed number of periodic sites thus
give diverging scaled masses. On nonperiodic sites in (6)
discarded heads cost $O(\epsilon)+o(1)$ in scaled maximum
by the kernel bound and (4), since each has at most one
delay per site. Bounded transient delays contribute $o(1)$
and the scaled pre-entrance term vanishes by (2) and the
uniform comparison. The remaining supremum is at most
$\phi(0)\max_C\|F_C\|_\infty$ in the limit. The maximum
exists when needed by summability of the bounds. Every
strictly smaller positive threshold has positive limiting
scaled count by continuity of a maximizing profile. This
gives the fixed-rank limits as well.
