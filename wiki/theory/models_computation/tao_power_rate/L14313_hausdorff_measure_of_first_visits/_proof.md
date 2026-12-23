---
name: theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_proof
desc: |
  Compute the logarithmic masses of complete integer blocks.
  Cover their images by formal sections. For the reverse
  bound, count all the pieces at one target together. Separate
  branches before restoring the laps.
tags: []
sources: []
created: 2026-12-23T00:43:16Z
updated: 2026-12-23T00:43:16Z
---

# theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313]].
We use the integer walk from L14031 and the formal section bound
from L14197. Only the last section needs separation of measures.
Set
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad \sigma=1/128,
 \qquad R(t)=\sqrt{t\log\log(16t)}\quad(t\ge1).
$$
For fixed $a>0$, $h(ar)/h(r)\to a$ as $r\downarrow0$.
Comparing covers in both directions gives $H(aE)=aH(E)$.
Translation and reflection preserve $H$. Write $S_a$ for the
image of a measure by $u\mapsto au$.

Every path ending at a first visit has distinct sites. The
reciprocal sum on such a path is absolutely bounded by
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 3]].
Consequently for an absolute $d_*>0$,
$$
 D_y(x)=\prod_{\substack{0\le i<t_y(x)\\T^i x\ {\rm odd}}}
         \left(1+\frac{1}{3T^i x}\right)^{-1}\in[d_*,1].        \tag{3}
$$
The formula also applies at targets divisible by three.
By [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
the weak limit $\mu_y$ exists with positive total mass at
each target prime to three. Partial summation against each
continuous test on $[d_*,1]$ gives the same limit with weights
$1/(x\ln X)$ for $x\le X$ in place of $1/X$.

## 1. Strict arrivals at integer targets

Reverse a path from a positive target $z$. Write $u_0=z$,
$Tu_i=u_{i-1}$, $b_i=[u_i\text{ odd}]$ for $i\ge1$,
$$
 k_j=\sum_{i=1}^j b_i,\qquad w_j=3^{k_j}2^{-j},\qquad
 Y_j=\tfrac13\sum_{i=1}^j b_i w_i,\qquad
 u_j=(z-Y_j)/w_j .
$$
The last identity follows by iteration and implies
$Y_j\equiv z\bmod 3^{k_j}$ in $\mathbb Z_3$. Use heights
$$
 E_j=\log(u_j/z)-\sigma j,\qquad
 e_j=(1-\sigma)j-\theta k_j,\qquad E_j=e_j+\log(1-Y_j/z).
$$
Strictness means $E_j>0$ at all positive dates of the path.
This implies $e_j>0$. The converse fails for the backwards
path $1,2,1$. On a strict path $0\le e_j-E_j\ll1$ by (3).
Also $w_j<2^{-\sigma j}$ for $j\ge1$, so
$$
              0\le Y_j\le C_0=\tfrac13\sum_{i\ge1}2^{-\sigma i}.
$$

A cut is a date whose height $E_j$ is strictly below all
later heights. In a finite strict path the first positive
cut is the **last** minimum over positive dates. Iteration
factors the path uniquely into complete blocks between cuts,
also in the presence of ties. Appending a strict continuation
rooted at the final integer preserves every earlier cut and
noncut. In fact earlier cuts are lower than the join, while
the later heights exceed it. Conversely, preserving the cut
at the join requires precisely such a strict continuation.

We recall two facts from the integer construction in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 1]],
before passage to a ternary limit or imposition of a bound
on $k_j$.

First, let $G_z(j,k)$ sum $z/u_j$ on strict paths of duration
$j$ and count $k$, including the empty path. The row is a
signed convolution
$$
 G_z(j,k)=\sum_{0\le i\le a\le j} A_{z,i}(a)
              2^{-(j-a)}\binom{j-a}{k-i},\qquad
 \sum_{a\ge n,i}|A_{z,i}(a)|\ll(1+n)^{-8}.
$$
Out of range binomial coefficients are zero. The row sum is
bounded and tends to $\kappa_z=\sum_{a,i} A_{z,i}(a)$, with
$\kappa_z\asymp1$ for $3\nmid z$ and zero otherwise. These
bounds include even and periodic $z$.

Second, from a root prime to three there is a probability
walk on complete blocks. A cylinder specifies a finite list
of blocks, including the cuts. For a list ending at $u=u_j$
its probability is
$$
                         \frac{z\kappa_u}{u\kappa_z}.           \tag{4}
$$
Only integers prime to three occur with positive probability.
Once a multiple of three occurs the only inverse steps are
doublings. At the successive cut dates $t_i$ the excess
$t_i-2k_{t_i}$ plus an absolutely bounded function of the
current integer is a martingale in the block index $i$.

## 2. The measure carried by strict paths

At fixed $z$ sum the weights $1/(x\ln X)$ on strict arrivals
$x\le X$ at $z$. For fixed $\epsilon>0$, the mass in the row
$G_z(j,\cdot)$ outside $|k-j/2|\le\epsilon j$ tends to zero.
Indeed truncate the absolutely summable convolution and use
binomial concentration for each remaining shift. Only
$j<\sigma^{-1}\log(X/z)$ can contribute at positive durations.
Thus the contribution of these exceptional counts to the
logarithmic sum tends to zero.

On the remaining counts,
$$
              \log(x/z)=\gamma j+O(\theta\epsilon j+1)
$$
with error at most $\theta\epsilon j$ plus an absolute
constant by (3). For small $\epsilon$ and large $X$, all
central counts enter up to $\log(X/z)/(\gamma+2\theta\epsilon)$
and none beyond $\log(X/z)/(\gamma-2\theta\epsilon)$. The
central row sums tend to $\kappa_z$. Summing through the
shorter and longer cutoffs gives lower and upper bounds
that agree in the limit as $\epsilon\downarrow0$.
The limiting mass is
$$
                       a_z=\frac{\kappa_z}{z\gamma\ln2}.        \tag{5}
$$
The finite sum is $O(1/z)$ uniformly for $X\ge2$ by the same
duration cutoff and the row bound.

Suppose $3\nmid z$. For a complete list ending at $u$, its finite
extensions preserving the cuts correspond to strict arrivals
at $u$, including arrival at time zero. Consequently the limit
on this cylinder is $a_u$, exactly $a_z$ times (4). At each
fixed block depth the masses exhaust $a_z$. Finitely many
cylinders therefore lose arbitrarily little limiting mass,
including any paths too short to reach that depth. On lists
of at least $j$ digits the remaining change of $1-Y_j/z$
is $O(2^{-\sigma j}/z)$ by the geometric bound. Approximating
continuous tests on these cylinders proves weak convergence
of the strict logarithmic sums of atoms at $D_z(x)$ to the
projection $\nu_z$ of the walk of mass $a_z$ by
$1-\lim_jY_j/z$. Take $\nu_z=0$ for $3\mid z$.

Let $K_z^*$ be the closure of strict corrections. It consists
of projections of infinite strict paths. Finite paths extend
by doublings with the same mark, and the tree of infinite
paths is compact with continuous projection. We claim
$$
                      H(E\cap K_z^*)\ll \nu_z(E)               \tag{6}
$$
for Borel $E$, uniformly in $z$. For multiples of three the
closure is a singleton. Otherwise let $F(v)$ be the formal
section of
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]].
Its offsets obey the congruence at $v$ and the conditions
$e_j>0$. For $3\nmid u_j$ an infinite path extending a complete
list to $u_j$ while preserving its cuts has projected value in
$$
                       1-\frac{Y_j+w_j F(u_j)}z .
$$
This set has measure $O(w_j/z)=O(1/u_j)$
by similarity and the formal upper bound. The cost is thus
$O(a_{u_j})$ by (5).

A path reaching a multiple of three gives one of countably
many offsets. Paths with $e_j\le\delta j$ infinitely often
give a null set for some $\delta>0$ by
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_proof|L14197, Section 4]].
All remaining paths have $E_j\to\infty$, hence have infinitely
many cuts. They occur in the space of infinite lists with
positive cylinder probabilities. In this countable alphabet
space the projection is continuous. Cover the preimage of $E$
by open sets of walk mass arbitrarily close to $\nu_z(E)$,
using the walk of mass $a_z$. Partition each open set into
disjoint cylinders by the shortest initial lists contained
in it. Summing their image costs proves (6).

## 3. Splitting first visits and taking closures

Fix the target $y$. If $y$ is nonperiodic put $w=y$. If it
is periodic, set aside the finitely many starts on the cycle
and partition all other visitors by their last site $w$ off
that cycle. There are finitely many possibilities since each
cycle site has at most two predecessors. In either case $w$
is nonperiodic and every visit to $w$ can be followed by the
fixed suffix to the first $y$. We use the first-visit notation
at $w$ also when $3\mid w$.

On a path through its first visit to $w$ take the earliest
minimum of $2^{\sigma i}T^i x$ up to that visit. Its site
$z$ satisfies
$$
      z\in P(w),\qquad 2^{\sigma i}T^i z\ge z
                           \quad(0\le i\le t_w(z)).             \tag{7}
$$
The path to $z$ is strict. Conversely every strict arrival
there works, since an earlier visit to $w$ would make $w$
periodic. For a cyclic $y$, an earlier visit to $y$ would
also prevent reaching $w$. Thus the pieces indexed by $w,z$
partition the visitors apart from the finite exception. Their
marks are the strict marks multiplied by $D_y(z)\in[d_*,1]$.

We use the following parity count. In any $2^\ell$
consecutive positive integers, the first $\ell$ forward bits
run through all binary words. Adding $2^i$ preserves the first
$i$ bits and changes the next state by $3^{J_i(x)}$, toggling
the next bit. This proves the assertion by induction. In an
interval of length $O(A)$ with $A\ge2^\ell$, the number with
at least $\eta\ell$ odd departures is $O_\eta(Ae^{-c_\eta\ell})$
for each fixed $\eta>1/2$. Cover by full periods and weight
each one by $v>1$ sufficiently close to one. The fraction in
one period is at most $((1+v)/(2v^\eta))^\ell$.

At fixed $w$, all sufficiently large $z\in[2^j,2^{j+1})$
in (7) satisfy $t_w(z)\ge128\log(z/w)\ge j$. We have
$T^jz\le3^{J_j(z)}(z/2^j+1)$ by iterating the affine steps.
Thus (7) forces $J_j(z)\ge (1-\sigma)j/\theta-O(1)>5j/8$
for large $j$. The parity count saves an exponential factor
in $j$. It follows that over these $z$ both $\sum 1/z$ and
$\sum h(C/z)$ converge for any fixed $C>0$, ignoring finitely
many large radii. We need no uniform tail as $w$ varies.

The uniform $O(1/z)$ bound of Section 2 permits summation of
the logarithmic limits over these pieces. By partial summation
the resulting measure is
$$
                       \mu_y=\sum_{w,z} S_{D_y(z)}\nu_z.        \tag{8}
$$
We next check that closure adds only an $H$-null set to the
union of the closed pieces. Work first at $w$, before the
fixed dilation $D_y(w)$. Except for at most countably many
left-isolated points of the closure, each limit $b$ can be
approached from below. Indeed the open gaps immediately to
the left of such isolated points are disjoint.

For intervals $(b-\epsilon,b)$ shrinking to $b$, choose a
mark $D_w(x)$ of shortest visit time in each interval. Its
minimum site $z$ satisfies
$$
              0\le D_w(z)-D_w(x)\le C_0/z
$$
by the strict offset bound. If $D_w(z)<b$, minimality forces
$x=z$. For small enough $\epsilon$ the visit has positive
duration since $D_w(w)=1$. Deleting the first step now gives
$D_w(Tx)\ge b$ by the same minimality, and
$D_w(Tx)-D_w(x)\le1/(3x)$ by (3). Hence in either case
$|b-D_w(z)|\ll1/z$. If some $z$ recurs along a subsequence,
$b$ is in its closed piece. Otherwise $b$ belongs to the
limsup of intervals of radius $O(1/z)$ about these suffix
marks. Their gauge costs are summable, so this limsup is
null. Restoring the fixed suffixes preserves nullity.

Apply (6) on each piece, using $D_y(z)\le1$ for the dilation
cost. Subadditivity and (8) give $H(E\cap K_y)\ll\mu_y(E)$
with an absolute constant.

## 4. Counts at the integer cuts

In one block of length $s$ rooted at any integer in the walk,
the heights at all positive dates are at least $E_s$.
For $0\le\ell<s$, comparison at $s-\ell$ and $s$, with
$0\le e_i-E_i\ll1$, yields
$$
        J_\ell(u_s)\ge\frac{(1-\sigma)\ell-O(1)}{\theta}.      \tag{9}
$$
Use indices local to the block here. At fixed $s,k_s$ the
endpoints lie in an interval of length $O(1/w_s)$ by the
bound on $Y_s$, and $1/w_s>2^{\sigma s}$. Take
$\ell=\lfloor\sigma s/2\rfloor$. The parity count with (9)
leaves $O(e^{-cs}/w_s)$ endpoints for some absolute $c>0$.
Each determines the block by forward iteration and costs
$O(w_s)$ in probability by (3) and (4). Summing over counts
shows that the conditional tail of the next block length
decays exponentially, uniformly over complete pasts.

The martingale of Section 1 consequently has increments
with uniform conditional exponential tails. By centering
and Taylor expansion the conditional exponential moment at
$\lambda$ is at most $\exp(C\lambda^2)$ for small
$|\lambda|$. If $M_i$ denotes the martingale, stop
$\exp(\lambda(M_i-M_0)-Ci\lambda^2)$ on first crossing a
level or at $2^p$ blocks. Taking both signs, with $|\lambda|$
a small constant times $A\sqrt{\log(2+p)/2^p}$, gives
$$
 \Pr\left(\max_{i\le2^p}|M_i-M_0|>
                A\sqrt{2^p\log(2+p)}\right)
                  \ll (2+p)^{-c A^2}
$$
for fixed $A$ and large $p$. Choose $A$ so this is summable.
Since $t_i\ge i$ and the correction is bounded, almost surely
$$
                    |t_i-2k_{t_i}|\le D R(t_i)                 \tag{10}
$$
at all sufficiently late cuts, with $D$ absolute. This uses
only actual integer blocks.

## 5. A uniform bound for the combined measure

Take any finite selection of the pieces in (8) with positive
mass. Count dates backwards from $y$, first following the fixed
path to $z$ and then its walk. At a cut let $j,k$ be the
combined duration and odd count, including the fixed path.
Then $|j-2k|\le(D+1)R(j)$ eventually by (10), since the
initial shifts are fixed. Restrict each walk without
renormalizing to paths where this holds at all combined cuts
from a common date $J$ onwards.

For an interval of length $r=2^{-N}$ take $N$ large, real.
Set
$$
                   T_0=\lceil N/\gamma + D'R(N)\rceil
$$
with $D'$ a sufficiently large absolute constant. Take $T_0$
larger than $J$ and all the fixed path lengths. Stop at the
first combined cut $j=T_0+a\ge T_0$. Write
$M=3^k2^{-j}/y$. Then
$$
 -\log(My)=\gamma j+\tfrac12\theta(j-2k)
    \ge\gamma j-\tfrac12\theta(D+1)R(j)
    \ge N+\gamma a/2 .
$$
Indeed $R(T_0)/R(N)\to1/\sqrt\gamma$ and $R'(t)\to0$.
In particular $M\le r2^{-\gamma a/2}$.

At fixed $j,k$ a stopped cylinder with endpoint $u$ has
first-visit mark $Mu\ge d_*$ by (3). Its mass before
restriction is $a_u\ll1/u\ll M$, and continuation changes
the mark by at most $C_0M$ by the strict offset bound at $u$.
Thus endpoints meeting the interval lie in a single interval
of length $O(r/M)$. Each integer $u$ determines its first
visit to $y$, the site $w$, the first tilted minimum through
$w$ and its complete list of cuts. There is no multiplicity
factor for the number of selected pieces.

The preceding cut, possibly the beginning of the walk, is
before $T_0$. Hence the last block has length greater than
$a$. With $\ell=\lfloor\gamma a/2\rfloor$ we have both (9)
and $2^\ell\le r/M$. The parity count leaves
$O((r/M)e^{-ca})$ integers, including bounded $a$. Multiplying
by the cylinder mass, summing over $O(R(j))$ counts and then
over $a$ gives the interval bound
$$
               O\left(r\sum_{a\ge0}e^{-ca}R(T_0+a)\right)
                     =O(h(r)).
$$
Here $R(T_0+a)\ll(1+a)R(T_0)$ and $R(T_0)\asymp R(N)$.

Only the allowed upper bound on $r$ depends on the finite
selection and $J$. There are no atoms by this interval bound.
Apply it to interval hulls of sufficiently fine covers of
$E\cap K_y$, which carries the restricted mass of $E$.
Then increase $J$ and exhaust the pieces by finite selections.
Equation (8) gives $\mu_y(E)\ll H(E\cap K_y)$ with an absolute
constant. This proves (1).

## 6. All visits and the intersection test

For nonperiodic $y$ we have $B_y=yK_y$. If $y$ has least
period $p$, set $\rho_y=W_p(y)$. The lap has an odd
departure, so (3)'s product formula over the lap gives
$0<\rho_y<1$. All later visits follow the first by whole laps,
whence
$$
             B_y=\{0\}\ \cup\ \bigcup_{i\ge0} y\rho_y^i K_y .
$$
Only zero is needed for closure across unbounded lap counts.
By (1), positivity of the visitor density and geometric
summation we have $0<H(B_y)<\infty$ in both cases.

Assume now the finite-place rational Subspace Theorem as
in L14174. We give the common-measure argument for two
targets. We use the separation proved in
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|L14174, Separating the measures]].
For $u,v$ prime to three and $\lambda>0$,
$S_\lambda\mu_u\perp\mu_v$ if $P(u)$ and $P(v)$ are
disjoint, or if $u=v$ and $\lambda\ne1$.

Let $C$ consist of the sites on the forward orbits of
$z,w$ that can still reach $z$ or $w$, including the targets.
This set is finite. A forward orbit with infinitely many visits
to these two targets repeats, and otherwise only its initial
segment through the last visit contributes. Take the finite
set of sites $u\notin C$ with $Tu\in C$. No such $u$ is on
either target's forward orbit, as it reaches a target via
$Tu$. Their visitor sets are disjoint, since after the step
to $Tu$ the trajectory stays on those forward orbits. Every
visitor to either target from outside $C$ passes exactly one
such $u$, immediately before first entering $C$.

For $y=z,w$, a visit via $u$ therefore has
$D_y(x)=D_u(x)D_y(u)$. The starts in $C$ are negligible,
as are visitors to multiples of three, which can only be
their successive doubles or the sites themselves. Passing
to limits in this finite partition gives
$$
             \mu_y=\sum_{\substack{u\notin C,\ Tu\in C\\
                                  3\nmid u,\ u\in P(y)}}
                              S_{D_y(u)}\mu_u .
$$
By separation, a nonzero common measure of $S_\alpha\mu_z$
and $\mu_w$ requires some $u$ visiting both targets with
$D_w(u)=\alpha D_z(u)$. Otherwise every pair of summands
across the two finite sums would be mutually singular.

If $H(sB_z\cap B_w)>0$, select a pair of fixed lap counts
$i,j$ with positive intersection, using count zero and factor
one off cycles. Dilating by $1/(w\rho_w^j)$ gives positive
measure on $\alpha K_z\cap K_w$ with
$$
                        \alpha=\frac{s z\rho_z^i}{w\rho_w^j}.
$$
By (1) and similarity, a positive multiple of $H$ restricted
to that intersection is dominated by both $S_\alpha\mu_z$
and $\mu_w$. Take the resulting $u$ and restore the indicated
laps after its first visits. At the resulting dates $t_z,t_w$
we have
$$
          uW_{t_w}(u)=w\rho_w^j D_w(u)
                    =s z\rho_z^i D_z(u)=s uW_{t_z}(u).
$$
Subtracting the earlier date from the later gives a path
in (2), with equality of dates giving the
identity. Conversely, appending such a path to every visit
and taking closures gives the stated inclusion. The included
set has positive measure. This proves (2).

The inclusion argument requires all visits. For example,
the step from one to two has multiplier $3/2$. All starts
above two that visit both sites reach two first and then halve
to one, so $\mu_1=\mu_2$. L14174 separates $S_{3/4}\mu_1$
from $\mu_2$. Thus the corresponding first-visit sets
$(3/2)K_1$ and $2K_2$ have null intersection by (1).
