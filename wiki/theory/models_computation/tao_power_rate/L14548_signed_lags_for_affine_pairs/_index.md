---
name: theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs
desc: |
  Two finite lists of iterates give a signed test for escape.
  On neighbors the sign cancels in the mean but weighting by
  the parity of the first start recovers the sum of squared
  escape densities. Growing prefixes predict the orientation.
tags: []
sources: []
id: L14548
statement: |
  Assume the finite-place rational Subspace Theorem. Use positive
  T(2u)=u, T(2u+1)=3u+2. Let J_m count odd departures before m.
  Put theta=log_2 3, gamma=1-theta/2 and Q=sum_E d_E^2 for
  natural densities of escaping components under meeting at
  arbitrary dates. Fix integers a>=0,I not both zero. Sample u
  uniformly through X with v=3^a u+I positive. Put B=log_2 X,
  t=ceil(6B), fix 0<=r<s finite and take integer r sqrt B<k<=s sqrt B.
  Let H be the indicator that T^(t+k)v=T^t u for some such k
  minus the indicator that T^(t+k)u=T^t v for some such k.
  Write D_m=a+J_m(v)-J_m(u), L=lim E_fair |D_m| on fair low
  input bits, and
  K=sqrt(gamma/pi)(exp(-r^2 gamma^3/theta^2)-exp(-s^2 gamma^3/theta^2)).
  For each sign d in {-1,1}, sqrt B Pr(H=d) tends
  to (L+d a)KQ. In particular sqrt B E H
  tends to 2aKQ. The signed measures sqrt B E[H delta_u] on Z_2
  converge weakly to a measure of total variation 2LKQ singular
  to Haar measure, of mass 2KQ 2^(-m) D_m(z) on the class z
  modulo 2^m. For any integers m tending to infinity with m<=B/2,
  sqrt B E[H sign(D_m)] tends to 2LKQ. On neighbors, a=0,I=1,
  sqrt B E[(-1)^u H] tends to 2KQ. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14125, L14135, L14311]
created: 2026-12-24T06:24:44Z
updated: 2026-12-24T07:28:36Z
---

# theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_proof|_proof]]: Retain the sign at a fair count gap and vary the remaining
time to recover its distribution. The two bounded visits
convert the gap to a lag. A stopped martingale bounds the
mass lost when the observed prefix grows.

***

**Compare $u$ and $3u$ at a late date. Count which site occurs
in the next few steps of the other path. The limiting difference
after scaling is a positive constant times the sum of squared
densities of escaping components.**

## Statement

Assume the finite-place rational Subspace Theorem. Use
$T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write $J_m(x)$
for the number of odd departures in the first $m$ steps from $x$.
Components group paths meeting at possibly different dates.
Write $d_E$ for their natural densities. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 Q=\sum_{E\text{ escaping}}d_E^2,
$$
where escape means tending to infinity.

Fix integers $a\ge0,I$ with $(a,I)\ne(0,0)$. Draw $u$ uniformly
from the positive integers through $X$ for which $v=3^a u+I>0$.
Put $B=\log_2 X$ and $t=\lceil6B\rceil$. Fix $0\le r<s<\infty$.
For integer lags $r\sqrt B<k\le s\sqrt B$ set
$$
 \begin{aligned}
 H={}&\mathbf1\{\text{some such }k:\ T^{t+k}v=T^t u\}\\
     &-\mathbf1\{\text{some such }k:\ T^{t+k}u=T^t v\},\\
 K={}&\sqrt{\gamma/\pi}\,
 \left(e^{-r^2\gamma^3/\theta^2}-e^{-s^2\gamma^3/\theta^2}\right).
 \end{aligned}
$$
Use each direction only once, regardless of the number of lags.
Let $D_m(u)=a+J_m(v)-J_m(u)$ and
$L=\lim_m\mathbb E_{\rm fair}|D_m|$, taking $u$ uniform modulo
$2^m$ in the fair expectation. This positive finite limit is
the function $h$ of David Leen, *Exact rates in Collatz
synchronization*, at the given affine state.

For each $\sigma\in\{-1,1\}$,
$$
 \begin{aligned}
 \sqrt B\,\Pr(H=\sigma)&\longrightarrow (L+\sigma a)KQ,\\
 \sqrt B\,\mathbb E H&\longrightarrow 2aKQ .
 \end{aligned}                                                \tag{1}
$$
In particular for $a=1,I=0$ a nonpositive lower limit in the
second line is equivalent to absence of escape.

On the binary integers $\mathbb Z_2$, the signed measures
$\sqrt B\,\mathbb E(H\delta_u)$ converge weakly to a measure
$\nu$ singular to Haar probability, with
$$
 \nu(z+2^m\mathbb Z_2)=2KQ\,2^{-m}D_m(z),\qquad
 \|\nu\|_{\rm TV}=2LKQ .                                      \tag{2}
$$
Here $m\ge0$ is fixed, any positive lift with positive partner
can be used, and the norm is total absolute mass. On neighbors
$a=0,I=1$, the unweighted signed limit vanishes but
$$
             \sqrt B\,\mathbb E\big((-1)^u H\big)\to 2KQ .
$$
For every integer sequence $m\to\infty$ with $m\le B/2$,
$$
       \sqrt B\,\mathbb E\big(H\operatorname{sgn}D_m(u)\big)
           \longrightarrow 2LKQ ,                             \tag{3}
$$
where $\operatorname{sgn}0=0$.

## What it says

The test needs neither a period bound nor an earlier meeting
test. Each fixed cycle eventually fits in the lag window in
both directions. An escaping path never repeats, so at most
one direction can work. When $Q>0$, the fraction of nonzero
comparisons whose sign the low bits fail to predict tends
to zero by (1) and (3).

## What it does not give

No estimate here forces the signed limit for $u,3u$ to be
nonpositive. The test does not exclude extra cycles. Singularity
in (2) permits a nonzero limit on a set of Haar measure zero.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
gives independent component labels on permanent disagreement.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
also keeps finite first-visit labels. The paper's lemma
**Two counts on separate paths** in `short_intervals.tex`
already gives the signed fair gap law for translates by
projection. Here the gap locates a directed visit between
two finite lists on the positive integers. The difference
cancels the contribution of all cyclic components.

**The search behind "new".** The comparison covers the theory
pages on affine coalescence, neighboring visits and two clocks,
and the paper's pair law, short intervals and several tracks.
It concerns this corpus only.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) derives
the orientation law, transfers the lag and proves (2) and (3).

**Dependency roles.** The proof uses the component law of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]],
the progression comparison of
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]],
the moving-offset estimate of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
and the fair and integer comparisons in L14311. The Subspace
Theorem enters through the transfer of labels and progressions.

## How to verify

Check the sign at the fair cut, the change from count units
to shortcut dates, the two directions on a cycle and the
cost of crossing a count tie before a growing observation.

## Roadmap

For the pair $u,3u$ it would suffice to bound the excess
of positive comparisons over negative ones by $o(X/\sqrt B)$
from above along any unbounded sequence of cutoffs.
