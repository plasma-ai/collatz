---
name: theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments
desc: |
  The generating function of scaled gap likelihood differences
  at depths q and 2q has one simple positive pole for each
  distinct mean halving count of an extra cycle. At orders
  from 3/2 to 2 its coefficients are absolutely summable
  exactly when there is no extra cycle. Escape is allowed.
tags: []
sources: []
id: L14360
statement: |
  On positive odd integers let g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x).
  Give b mass Q{b}=c/b^2, c=8/pi^2. For each integer q>=1 let Q_q
  be the law of (g(S^i b))_(0<=i<q) under Q, continuing at one.
  Let P_q have independent gaps with probability 3/4^a at each
  integer a>=1. Fix a real 0<theta<=1 and put
  M_q=c^(-theta)(3/16)^(q theta) E_(P_q)[(Q_q/P_q)^(1+theta)],
  R_q=(16/9)^(q theta)(M_q-M_(2q)). The series sum_(q>=1) R_q t^q
  converges near zero and extends meromorphically to |t|<1.
  Its positive real poles there are simple with negative residues,
  exactly at (9/2^(2s/p))^theta for the cycles of S other than {1},
  where p is the least period and s the sum of g over one lap.
  Equal ratios s/p give one pole. Any such cycle forces R_q>=A B^q
  for some A>0 and B>1 at every sufficiently large q. For
  1/2<=theta<=1 the sum of |R_q| over q>=1 is finite iff {1}
  is the only cycle. No assumption on escape or the number of
  cycles is required. [map: positive odd return S]
status: proved
tier: 0
depends_on: [L6000]
created: 2026-12-23T00:39:49Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments/_proof|_proof]]: Replace each word mass inside the power by the mass of the
sampled start. Subtract the hit limit at twice the depth and
sum each cycle from its first entry. Distinct departures
suffice to control the numerators on compact subdisks.

***

**One fixed likelihood order gives a simple positive pole for
each distinct mean halving count on the extra cycles.**

## Statement

For every positive odd integer $b$ take $x_0=b$ and
$$
 g(x)=v_2(3x+1),\qquad x_{i+1}=Sx_i=\frac{3x_i+1}{2^{g(x_i)}}.
$$
Continue at one with gaps of two. Give $b$ probability
$Q\{b\}=c/b^2$ with $c=8/\pi^2$, including multiples of three.
For $q\ge1$ let $Q_q$ be the resulting law of the word
$(g(x_0),\ldots,g(x_{q-1}))$. Under $P_q$ the gaps are independent
with mass $3/4^a$ at each integer $a\ge1$. Fix $0<\theta\le1$ and set
$$
 M_q=c^{-\theta}\left(\frac3{16}\right)^{q\theta}
      \mathbb E_{P_q}\left[\left(\frac{Q_q}{P_q}\right)^{1+\theta}\right],
 \qquad R_q=\left(\frac{16}9\right)^{q\theta}(M_q-M_{2q}).
$$

Call an $S$-cycle $\Gamma$ other than $\{1\}$ extra. Write $p_\Gamma$
for its least period and $s_\Gamma=\sum_{u\in\Gamma}g(u)$. The series
$$
                   F_\theta(t)=\sum_{q\ge1} R_q t^q
$$
converges near zero and extends meromorphically to $|t|<1$.
Its positive real poles in the disk are simple with strictly negative
residues. Their set is exactly
$$
 \left\{\left(\frac9{2^{2s_\Gamma/p_\Gamma}}\right)^\theta
                  : \Gamma\text{ extra}\right\}.               \tag{1}
$$
An extra cycle forces $R_q\ge A B^q$ for all sufficiently large $q$,
with $A>0$ and $B>1$ depending on the cycle and $\theta$. For
$1/2\le\theta\le1$,
$$
       \sum_{q\ge1}|R_q|<\infty
       \quad\Longleftrightarrow\quad
       \{1\}\text{ is the only } S\text{-cycle}.                \tag{2}
$$
These conclusions allow infinitely many cycles and escaping orbits.

## What it says

The leading limit of $M_q$ comes entirely from starts reaching one.
The difference removes that limit. After replacing word masses
by individual masses, each start contributes a term that repeats
with a fixed multiplier per lap once it enters an extra cycle.
Everything else gives a series analytic in the open disk, with
absolutely summable coefficients in the range of (2). Taking
$\theta=1$ uses only the second moments.

## What it does not give

Equal values of $s_\Gamma/p_\Gamma$ give the same positive pole.
The locations alone do not separate the periods or give basin
densities. The proof need not rule out cancellations at nonreal
roots, and gives no continuation across the unit circle. Neither
(1) nor (2) rules out escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
uses the mean log correction on each lap in a limit law for inverse
gaps. The Fourier means of
[[theory/g2_divergence/L14052_cycle_densities_from_fixed_differences/_index|L14052]]
and the moving levels of
[[theory/g2_divergence/L14053_moving_levels_of_first_crossings/_index|L14053]]
group basin densities by the shortcut odd fraction $p_\Gamma/s_\Gamma$.
[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_index|L14193]]
sums repeated visits to targets in a finite box. Here the positive
poles of one forward word series give all the ratios without
a target cutoff.

**The search behind "new".** On 2026-12-23 the search covered
the ledger, theory and research pages and library cards for
likelihood ratios and moments, forward gap words, positive real
poles, meromorphic continuation, $8/\pi^2$ and $625/729$.
There was no outside literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and argument
come from working notes on likelihood moments of odd returns.
Two Astra readers independent of the writers and the card author
checked the word replacement, the first lap, convergence over
all cycles and the summability argument. The card author derived
the [proof](_proof.md) from the definitions and the one input
below. These readings confer no verification tier.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
at lower cutoff one bounds the reciprocal sum on distinct
shortcut segments. This tier 0 estimate is used without rederivation
only for absolute summability. The pole calculation uses an
elementary harmonic bound.

## How to verify

Check the last odd bit when counting the sources of a word.
Apply the estimate for the limiting moment at $2q$ and keep the
individual terms at $q$. Check entry at date zero and at a positive
date separately, then bound the denominators on each compact subdisk.
The proof requires no finite search.

## Roadmap

Ruling out positive poles in (1) for one fixed $\theta$ would prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
since each positive shortcut cycle has an odd site and the ordinary
cycle gives $\{1\}$ under $S$. The continuation gives no such exclusion.
