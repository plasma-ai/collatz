---
name: theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows
desc: |
  A growing interval has at least k synchronized classes with
  probability of order the capped ratio of its binary length
  to the square root of the octave index, raised to the number
  of pairs. Signed transitions between all neighboring labels
  have a summable bound. Unsigned transitions need not.
tags: []
sources: []
id: L14552
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Write
  Z_t(x)=(T^t x,J_t(x)), where J_t counts odd departures
  before t. For x uniform among integers in [2^b,2^(b+1)),
  take all 2^L consecutive starts from x without clipping.
  Let N_t count distinct Z_t there, N_infty its limit, H_R
  the number of distinct sites of first entry into [1,R]
  ignoring misses. Fix k>=3, p=k(k-1)/2, t=floor(b/2).
  For some fixed positive integer R=R(k), each of N_t,
  N_infty and H_R is at least k with probability comparable
  to min(1,(L/sqrt(b))^p), uniformly for integers b,L
  sufficiently large in terms of k. The upper bounds hold
  for all L>=1. Assume the finite-place rational Subspace
  Theorem for the lower bounds on N_infty and H_R.
  On the octave including its right endpoint let f be any
  function of Z_t into a countable set. Put D_x equal to
  unit mass at (f(x),f(x+1)) minus unit mass at the reverse
  pair. Uniformly over f and intervals I of left endpoints
  in the octave excluding its right endpoint, the l1 norm
  of sum_(x in I) D_x/x is O(b^(-3/2)). For a fixed label
  function satisfying this factorization on all sufficiently
  large octaves the series converges in l1 in natural order
  with tail O(B^(-1/2)) from 2^B. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14006, L14125, L14130, L14131, L14135, L14181, L14401]
created: 2026-12-24T06:22:16Z
updated: 2026-12-24T06:22:34Z
---

# theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|_proof]]: Restart the family estimate to bound high moments of the
number of classes. Separate selected tracks before removing
their ternary progressions in pairs. Double the spacing of
neighboring labels to charge signed changes to triples.

***

**For each fixed $k\ge3$, every pair among the $k$ classes
contributes one power of $L/\sqrt b$ to the probability
when $L\le\sqrt b$.**

## Statement

Use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Let $J_t(x)$ count the odd departures before date $t$ and put
$Z_t(x)=(T^t x,J_t(x))$. Two starts synchronize if their states
$Z_t$ agree at some common date. Such agreement persists.

For positive integers $b,L$, choose $x$ uniformly among the
integers in $[2^b,2^{b+1})$. In the entire window of $2^L$
integers starting at $x$, count the distinct states at date
$t$ by $N_t$. Put $N_\infty=\lim_{t\to\infty}N_t$. For each
start take the first visit, including date zero, to $[1,R]$.
Let $H_R$ count distinct sites of these visits, ignoring misses.

Fix $k\ge3$, $p=\binom k2$ and put $t=\lfloor b/2\rfloor$.
For some fixed integer $R=R(k)$, for each
$W\in\{N_t,N_\infty,H_R\}$,
$$
 \Pr(W\ge k)\asymp_k\min\{1,(L/\sqrt b)^p\} .                 \tag{1}
$$
This holds uniformly for $b,L$ sufficiently large in terms
of $k$, with the upper bounds valid for all $L\ge1$. Assume
the finite-place rational Subspace Theorem for the lower
bounds on $N_\infty$ and $H_R$.

On the integers of $[2^b,2^{b+1}]$ take any function $f$
of $Z_t$ with countably many possible labels. For a unit
point mass $\delta$ put
$$
 D_x=\delta_{(f(x),f(x+1))}-\delta_{(f(x+1),f(x))}.
$$
Uniformly over these functions and intervals $I$ of integers
in $[2^b,2^{b+1})$,
$$
             \left\|\sum_{x\in I} D_x/x\right\|_1
                   \ll b^{-3/2}.                             \tag{2}
$$
The norm sums over all ordered pairs of labels. For fixed $f$
factoring this way on all sufficiently large octaves, the series
converges in $\ell^1$ in natural order with tail $O(B^{-1/2})$
from $2^B$.

## What it says

For $k=3$, $R=R(3)$ and $L=\lfloor b^\alpha\rfloor$, $\alpha>0$, the
starts with at least three landing sites have finite reciprocal
sum exactly for $\alpha<1/6$. Indeed each octave contributes
between one half and one times its probability in (1).

The labels in (2) can be synchronized classes or first visits to
a fixed finite set with a symbol for a miss. The latter can keep
both the visit date and the odd count, since all sites through
$t$ are at least $2^{b-t}$.

## What it does not give

The lower bound does not give $k$ distinct components under
meetings at arbitrary dates. The signed estimate allows large
mass in each orientation. For example, label by visiting five.
Both five and 85 have positive visitor density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]],
and 85 goes to 128 and then halves down to one. Thus the
two-label law of L14401 gives positive order $1/\sqrt b$ for
each orientation on an octave by subtraction of cumulative
counts, under its arithmetic input.

## What was on file and what is new

The whole interval theorem in
`paper/parts/p02_two_starts/short_intervals.tex`
counts windows with at least two classes. Its simultaneous
comparison treats $\sqrt b=o(L)$ and caps the cost of small
fractions. L14181 treats specified tracks.
[[theory/models_computation/tao_power_rate/L14502_runs_of_one_charge/_index|L14502]]
counts runs of a charge and uses triples in fixed windows.
[[theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals/_index|L14427]]
constructs intervals with many first visit dates.
[[theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices/_index|L14439, proof §2]]
bounds failure of agreement for many translates.
Here high moments control all remaining classes in a growing
window. A separated selection survives to distinct landing
sites. The signed bound uses only three specified translates
at each of a sequence of spacings.

## Standing

Author-recorded at tier 0. The statement and arguments come
from working notes on neighboring labels and a separate
calculation removing logarithmic factors. The card author
checked the two arguments and derived (2) directly from
the three-track estimate in the [proof](_proof.md). The inputs
below are taken at tier 0 without repeating their proofs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls adjacent pairs sorted by count.
[[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_proof|L14181, proof]]
supplies the uniform product estimates and stopped comparison.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes the ternary progression and
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives permanent disagreement and the joint landing law.
These last two uses take the finite-place rational Subspace
Theorem through those claims.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the head and first visit laws.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
truncates the visit time, and
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof (4) and (8)]]
bounds the largest landing atom.

## How to verify

Check the restart after subtracting the least count and the
loss from conditioning on separated positions. Compare the
progression modulus to the new interval length. Check the
landing atom bound with a singleton target. In (2) retain
both end fragments in doubling the spacing.

## Roadmap

The orders in (1) leave the leading constants open. An upper
bound on unsigned changes of component below the scale of
L14401 would address a different question.
