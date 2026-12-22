---
name: theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_proof
desc: |
  Compare fixed finite hits to passage by the fair walk. Recover
  the tilted minimum from the first site in a large fixed interval
  and divide by the visitor density at one.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

***

For [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
use the finite-set argument and the first-entrance reduction
in `paper/parts/p01_one_random_start/fair_walk_coupling.tex`,
`sec:fair_walk_coupling`. Write $P_w$ for the uniform law on
positive integers through $2^w$ and $b_v=\sigma\sqrt{v/\gamma}$.

## Passage by the walk

Use [[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|the coupling of L14129]]
with fixed $r\ge2$, $v>r$. Let $A_i$ count the ones among the
first $i$ fair bits. Then $v_i=v-i+\theta A_i$ and $\tau$ is
the first time $v_i\le r$. This fixed $r$ is $o(\sqrt v)$,
as required for `fair_walk_passage_time`.

The sums $D_i=v-v_i$ have independent identically distributed
increments of mean $\gamma$ and variance $\theta^2/4$. At
$n=\lfloor u_v(s)\rfloor$ for fixed real $s$ and large $v$,
passage means $\max_{i\le n}D_i\ge v-r$. Reversing the
increments shows that $\max_{i\le n}D_i-D_n$ has the law of
$\max_{i\le n}(-D_i)$. The latter is bounded by an almost
surely finite random variable by the strong law of large
numbers, since the increments are bounded and $\gamma>0$.
The excess divided by $\sqrt n$ therefore vanishes in
probability. Since $\gamma\sigma=\theta/2$,
$$
              \frac{v-r-\gamma n}{(\theta/2)\sqrt n}\to-s.
$$
The central limit theorem for independent identically
distributed variables of finite positive variance gives
$\Pr(\tau\le u_v(s))\to\Phi(s)$. Monotonicity and a finite
grid with arbitrarily small successive normal masses, including
the tails, give uniformity in $s$.

## First visits to a fixed finite set

Set $d=\lceil cr^{1/8}\rceil$ using the delay constant of
L14129. On success $T^{\tau+j}x=T^jx'$ for $j\ge d$.
We exclude early hits as in `fair_walk_coupling_avoid`.
Require $\log_2 x\ge v-r/4$ and $\log_2 x'\ge3r/4$.
These restrictions cost $O(2^{-r/4})$ since $v_\tau>r-1$
and the conditional restart law holds before excluding failures.
By `fair_walk_coupling_count` in the
[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_proof|proof of L14129]],
$|J_t(x)-A_t|\le C(1+v_t)^{1/4}$ for $t\le\tau$ on the
same success event. Each odd step multiplies by at least
$3/2$, so
$$
 \log_2 T^t x\ge v_t-r/4-\theta C(1+v_t)^{1/4}.
$$
The right side increases with $v_t\ge r-1$ for large $r$.
Each further step loses at most one bit of height. Hence the
minimum height through $\tau+d$ is at least
$3r/4-1-\theta C r^{1/4}-d$. For $x'$ through $d$ it is at
least $3r/4-d$. Both tend to infinity. For fixed finite $F$,
outside probability $p_r=o(1)$ as $r\to\infty$ uniformly in
$v>r$, the first sites agree, including misses, and on a hit
$t_F(x)=\tau+t_F(x')$.

For this fixed $r$, let $h_r$ be the largest finite $t_F(y)$
among integers $1\le y\le2^r$, or zero if there are none.
By [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]],
$$
 \delta_r=\sup_{r-1<w\le r}
 d_{\rm TV}(\mathcal L_{P_w}(\Lambda_F),\varpi_F)\to0.
$$
Given the bits, $\tau$ is known and $x'$ has law $P_{v_\tau}$.
Before discarding any paths, for every $S\subseteq F$ and
$u\in\mathbb R$,
$$
 |\Pr(\tau\le u,\ \Lambda_F(x')\in S)
        -\Pr(\tau\le u)\varpi_F(S)|\le\delta_r .
$$
Thus the joint probability for $x$ at $u$ lies between
$$
 \Pr(\tau\le u-h_r)\varpi_F(S)-\delta_r-p_r
 \quad\text{and}\quad
 \Pr(\tau\le u)\varpi_F(S)+\delta_r+p_r .
$$
The lower bound uses $S\subseteq F$, so the event requires
a hit. At $u=u_v(s)$ take $v\to\infty$ first. The shift
$h_r/b_v$ vanishes for fixed $r$ and $\Phi$ is uniformly
continuous. Then let $r\to\infty$. All bounds are uniform
in $s$ and $S$.

## The first tilted minimum

Fix a positive integer $M$ and let $I=\{1,\ldots,M\}$.
When $\Lambda(x)\in I$ the first visit to $I$ occurs by
$t_\Lambda(x)$. At its site $j=\Lambda_I(x)$ the tail rule
of `label_facts` (a), (c) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
gives
$$
 \Lambda(x)=\Lambda(j),\qquad
 t_\Lambda(x)=t_I(x)+t_\Lambda(j),\qquad
 0\le t_\Lambda(j)\le16\log_2 M.
$$
For arbitrary $S\subseteq\mathbb Z_{>0}$ use the finite-set
result with $S_M=\{j\in I:\Lambda(j)\in S\}$. Except on
$\{\Lambda(x)>M\}$ the site tests agree and the threshold
for $t_I$ changes by at most $16\log_2 M$. This bounded shift
costs $o(1)$ uniformly in $s,S$ as $v\to\infty$ at fixed $M$.
Comparing the site tests alone and taking their limits gives
$$
 |\varpi_I(S_M)-\varpi(S)|\le\varpi((M,\infty)).
$$
By L14130 the discarded probability has this same tail limit.
The limsup of the uniform joint error is therefore at most
$2\varpi((M,\infty))$, which tends to zero.

## Visitors

As in `corollary_a1_arrival_time`, proved in
`paper/parts/p01_one_random_start/arrival_time.tex`, take
$F=S=\{1\}$. The visitor set $V$ is invariant because
$1\mapsto2\mapsto1$. Also $1$ is a head since every later
tilted value exceeds one. Thus L14130 gives
$$
 \Pr(x\in V)\to\rho=\varpi_{\{1\}}(\{1\})
                    =\varpi(V)\ge\varpi(\{1\})>0 .
$$
The joint probability is $\rho\Phi(s)+o(1)$ uniformly in $s$.
Division by $\Pr(x\in V)$ gives the claimed conditional law.
Substituting $\gamma\ln 2=\tfrac12\ln(4/3)$ and
$\theta\ln 2=\ln 3$ gives the center and scale in natural logs.
For fixed $c>1/\gamma$ the normalized threshold for $cv$ is
$(c-1/\gamma)\sqrt{\gamma v}/\sigma\to\infty$. The fraction
of visitors arriving later tends to zero, so their number is
$o(X)$. This includes $c=5$ because $3^5<2^8$.
