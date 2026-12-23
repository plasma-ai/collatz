---
name: theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits
desc: |
  A sharp deadline makes every later comparison of two neighboring
  visits to one agree with the permanent comparison outside a set
  of probability o(1/sqrt(k)) in octave k. Two finite visits prove
  sharpness. On prescribed progressions a count with two deadlines
  recovers each direction of permanent disagreement.
tags: []
sources: []
id: L14417
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. Let tau be
  the first date at one, including zero, with infinity on a miss.
  Put X=2^k for positive integers k, theta=log_2 3,
  gamma=1-theta/2 and t=k/gamma. Draw x uniformly in [X,2X).
  Let D_h indicate exactly one of x,x+1 visiting by integer
  h>=0 and D_infty exactly one ever visiting. For real H_k,
  Pr(exists h>=H_k with D_h different from D_infty)=o(1/sqrt(k))
  iff (H_k-t)/sqrt(k) tends to positive infinity. For every
  fixed A>0 some B>A gives probability at least c_A/sqrt(k),
  c_A>0, for each ordering e,l of x,x+1 and each common prescribed
  parity of the finite times tau(e),tau(l), with both t-tau(e)
  and tau(l)-t in [A sqrt(k),B sqrt(k)], for all large k.
  For deterministic integers 1<=s<=X use x,x+s instead. If
  a_k tends to positive infinity then except with probability
  o(sqrt((1+ln(1+s))/k)) uniformly in s, D_h is zero for all
  h<=t-a_k sqrt(k), equals D_infty for all h>=t+a_k sqrt(k),
  and any eventual intersection has a witness with both dates
  at most t+a_k sqrt(k).
  Assume the finite-place rational Subspace Theorem for the
  following conclusions. Fix 0<epsilon<1 and finitely many odd
  primes. The sharp deadline and two finite visit results for
  neighbors hold also in any class modulo q<=X^(1-epsilon)
  supported on those primes, uniformly. Let p be the natural
  density of visitors to one and L the limiting mean of
  abs(J_m(u+1)-J_m(u)) for u uniform through 2^m, with J_m
  counting odd departures before m. In each such class the count
  of X<=x<2X-1 with tau(e)<=a and tau(l)>b is
  (2L sqrt(gamma/pi) p(1-p)+o(1)) X/(q sqrt(k)) for either
  ordering, uniformly for integer b>=a>=t+a_k sqrt(k).
  A zero lower limit after division by X/(q sqrt(k)) along
  any such choices is equivalent to all positive starts hitting
  one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13794, L13822, L14125, L14130, L14131, L14135, L14311]
created: 2026-12-23T03:04:55Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_proof|_proof]]: Control finite waits only on binary classes where the pair
has yet to agree. Build two separated finite waits by stopping
the difference of odd counts. Transfer both waits together
to progressions and evaluate permanent disagreement.

***

**Two neighbors can both reach one and still give different
answers throughout a window of width comparable to $\sqrt k$.
Beyond every diverging multiple of that scale, one exceptional
set suffices for all later comparisons.**

## Statement

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Write
$\tau(y)=\min\{h\ge0:T^h y=1\}$, with infinity for an empty set.
For positive integers $k$ put
$$
 X=2^k,\qquad \theta=\log_2 3,\qquad
 \gamma=1-\theta/2,\qquad t=k/\gamma .
$$
Draw an integer $x$ uniformly in $[X,2X)$. For $x,x+s$ define
$D_h$ to indicate that exactly one first visit is by date $h$,
a nonnegative integer. Let $D_\infty$ indicate that exactly one
first visit is finite.

**Neighbors.** For $s=1$ and any real sequence $H_k$,
$$
 \sqrt k\,\Pr(\exists h\ge H_k:\ D_h\ne D_\infty)\longrightarrow0
 \quad\Longleftrightarrow\quad
 \frac{H_k-t}{\sqrt k}\longrightarrow+\infty .                  \tag{1}
$$
For every fixed $A>0$ there exist $B>A$ and $c_A>0$ such that
for all large $k$, either prescribed ordering $(e,l)$ of $x,x+1$
and either prescribed parity $\alpha$,
$$
 \Pr\left(
 \begin{gathered}
   t-\tau(e),\ \tau(l)-t\ \in [A\sqrt k,B\sqrt k],\\
   \tau(e)\equiv\tau(l)\equiv\alpha\pmod 2
 \end{gathered}
 \right)\ge c_A/\sqrt k .                                      \tag{2}
$$

**Other spacings.** Take any $a_k\to+\infty$ and write
$h_\pm=t\pm a_k\sqrt k$, $b_s=\sqrt{1+\ln(1+s)}$.
For deterministic integers $1\le s\le X$, outside probability
$o(b_s/\sqrt k)$ uniformly in $s$, all three assertions hold.

- $D_h=0$ for every $h\le h_-$.
- $D_h=D_\infty$ for every $h\ge h_+$.
- If the orbits intersect, some $0\le i,j\le h_+$ satisfy
  $T^i x=T^j(x+s)$.

**Progressions and two deadlines.** Assume the finite-place
rational Subspace Theorem for this part. Fix $0<\epsilon<1$
and a finite set of odd primes. Restrict $x$ to any one class
modulo $q\le X^{1-\epsilon}$ supported on these primes, including
$q=1$. For neighbors (1) and (2) hold uniformly in this sample.
In particular (1) holds along every sequence of allowed classes.
The proof transfers any event determined by the two first times
and empty on identical times with error $o(1/\sqrt k)$.

Let $p$ be the natural density of starts reaching one. Write $J_m$
for the odd count among the first $m$ departures and put
$$
 L=\lim_{m\to\infty}2^{-m}\sum_{u=1}^{2^m}|J_m(u+1)-J_m(u)|.
$$
For either prescribed ordering $(e,l)$ of $x,x+1$, count the
integers in the class satisfying
$$
          X\le x<2X-1,\qquad \tau(e)\le a,\qquad \tau(l)>b .
$$
Uniformly in the classes and finite integer deadlines $b\ge a\ge h_+$,
this count is
$$
 \left(2L\sqrt{\gamma/\pi}\,p(1-p)+o(1)\right)
                         \frac{X}{q\sqrt k}.                     \tag{3}
$$
One may in particular take $b\ge a\ge\lambda k$ for any fixed
$\lambda>1/\gamma$. The lower limit of the count divided by
$X/(q\sqrt k)$ is zero along any such choices if and only if
every positive integer visits one.

## What it says

For example, count $x\equiv16\bmod27$ in the indicated range
for which $x+1$ reaches one by $5k$ and $x$ has yet to reach
one at $200k^2$. Here $5>1/\gamma$ since $3^5<2^8$.
A single permanent miss forces a positive
limiting normalized count even in this direction alone.

In (1) one can select the date after seeing the pair. The pairs
in (2) have equal states at every common date after both arrivals.
Their cumulative odd counts still differ by at least a constant
times $\sqrt k$. Increasing $A$ makes this constant arbitrarily
large.

## What it does not give

The necessity in (1) concerns the union over later dates. It gives
no necessity statement for a test at a single early date. Uniformity
in $s$ bounds the supremum of the probabilities and allows no choice
of spacing based on the sample. No sharpness for intersection at
unequal dates is asserted. Formula (3) leaves $p$ undetermined.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|L13734 (c1)]]
counts pairs with an arm still avoiding a polynomial height at
a margin of order $\sqrt{k\ln k}$.
[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index|L13875]]
compares unequal endpoints at a common date, and
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055]]
tests one arrival on pairs unequal at date $k$ and estimates
energies of truncated waits.
[[theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_index|L14366]]
uses a common height ceiling and reciprocal weights.

L14311 already gives the permanent coefficient in (3) by its
conditional component law. The new comparison controls the error
of replacing permanent labels by two finite deadlines. It gives
the sharp margin for agreement at all later dates and exhibits
two finite arrivals on opposite sides of the central window.

**The search behind this comparison.** The ledger and related
theory, research and library pages were searched on 2026-12-23
for neighboring arrivals, directed changes, late deadlines,
postcritical survival and permanent disagreement. The comparison
is confined to this corpus.

## Standing

Proved at tier 0. The argument comes from working notes on late
comparisons and on two directed deadlines. Separate Astra readers
checked the notes on both orders of arrival and the fixed linear
margin in a prescribed class independently of this writeup.
No independence from the authors of the notes is assumed. The
card author derived the estimates in the [proof](_proof.md),
including the joint transfer of (1) and (2) to progressions
and the resulting shorter margin in (3). The inputs below were
checked for scope and used at tier 0 without rederiving their
proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the probability of failing to agree in site and count.
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822 (1) and (3)]]
control entrance and centered counts after fixing low bits.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
supplies the invariant density and positive head masses.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives tightness of finite waits on the square root scale.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares translations and pure powers of three.

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311 (1) to (3)]]
supply $L$ and the joint law on permanent failure.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
transfers both first visits on each retained binary class.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
gives a separate one-arm proof of the finite comparison at fixed
linear margins. These class comparisons and the component law
use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through those cards, with fixed forms and dimension at each
tolerance and fixed prime support enlarged by three. The library
records a check of the statement and imports the theorem.

## How to verify

Check that each exceptional prefix is selected using only low bits.
In the walk argument condition on the directions of moves before
estimating their durations. In the transfer compare both samples
with the same unrestricted interval, and multiply the uniform
error by the mass of prefixes still separate. For the coefficient
retain just one ordering of the two components.

## Roadmap

A vanishing normalized count in (3) along one sequence, even for
the single class and ordering above, would prove convergence.
The missing estimate is an upper bound giving that saving.
