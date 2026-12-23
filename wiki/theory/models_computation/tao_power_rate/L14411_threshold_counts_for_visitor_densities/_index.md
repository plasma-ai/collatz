---
name: theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities
desc: |
  At each positive visitor density threshold, a finite signed
  count gives the number of escaping components above it.
  A local correction counts entries into extra cycles. Stopping
  at a tilted minimum gives summable weighted errors but leaves
  the sign needed to exclude a single escape undetermined.
tags: []
sources: []
id: L14411
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Let lambda_y
  be the natural density of starts ever visiting y, including
  time zero. Let a_y>=b_y be the parent densities at y, padding
  with zero. For t>0 put Z_f(t,y)=[f_y>t]-sum_(Tu=y)[f_u>t],
  L(t)=#{y>2 : b_y>t and lambda_y-a_y<t}. Then Z_lambda has
  support of size <=2/t and its sum over y counts components
  under meeting at arbitrary dates with no cycle and natural
  density >t. L(t) counts nonperiodic u with Tu on a cycle
  other than {1,2} and lambda_u>t. Both counts are finite.
  Their sum I(t) is nondecreasing as t decreases. Every start
  reaches one iff liminf_(t->0+) I(t)<1, equivalently iff
  liminf_(h->0+) h^(-1) integral_h^(2h) I(t) dt<1.
  For rational 0<tau<=1/128 stop at the first minimum of
  2^(tau j) T^j x over integers j>=0. Write R_y,V_y for the
  densities visiting y strictly before the stop and from the
  stop onward respectively, counting each start once per event.
  Write pi_y for the density stopping at y. Both Z_R and
  Z_pi have finite support and sum zero. For some absolute
  c>0, Z_lambda-Z_R-Z_pi vanishes at y<=c/t. Put
  A(t)=sum_y abs(Z_lambda(t,y)-Z_R(t,y)). If any orbit escapes
  then A(t) >> log log(1/t) as t tends to zero with tau fixed.
  Assume the finite-place rational Subspace Theorem and the
  three integer checks of L14098 for the following bounds.
  For every 0.906311<p<1 there are rational 0<tau<1/128 and
  0.906311<q<p such that for 0<t<1 the number of y with
  min(R_y,V_y)>t is O(t^(-q)(1+log(1/t))) and
  integral_0^1 (A(t)+L(t)) p t^(p-1) dt is finite.
  Thus h^(-1) integral_h^(2h) (A(t)+L(t)) dt=o(h^(-p)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13817, L13905, L14098, L14132]
created: 2026-12-23T03:00:58Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof|_proof]]: Cover each marked set by finitely many forward paths.
Count vertices and edges after the last merger. A second
forest ends at the first tilted minima and bounds the
overlap. Runs of these minima force absolute error on escape.

***

**Count sites above a visitor density threshold with no parent
above it, then subtract sites with two such parents. The difference
counts escaping components above that threshold.**

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on the positive integers.
Count a start once if it visits $y$ at any nonnegative date,
and write $\lambda_y$ for the natural density of those starts.
Two paths belong to the same component if they meet at possibly
different dates. Write $\rho_C$ for the natural density of a
component $C$. Call it escaping if it contains no cycle.

Order the densities of the parents $u$ with $Tu=y$ as
$a_y\ge b_y$, padding with zero. Use brackets for indicators.
For $t>0$ set
$$
 \begin{aligned}
 Z_f(t,y)&=[f_y>t]-\sum_{Tu=y}[f_u>t],\\
 L(t)&=\#\{y>2:b_y>t,\ \lambda_y-a_y<t\},\\
 I(t)&=\sum_y Z_\lambda(t,y)+L(t).
 \end{aligned}
$$
The support of $Z_\lambda(t,\cdot)$ has size at most $2/t$.
The two counts are finite and satisfy
$$
 \begin{aligned}
 \sum_y Z_\lambda(t,y)
   &=\#\{C\text{ escaping}:\rho_C>t\},\\
 L(t)&=\#\{u\text{ nonperiodic}:Tu\text{ periodic},\ Tu>2,\ \lambda_u>t\}.
 \end{aligned}                                                   \tag{1}
$$
In particular $I(t)$ is a nonnegative integer, nondecreasing
as $t$ decreases. Every positive start reaches one if and only if
$$
 \liminf_{t\downarrow0} I(t)<1,
 \qquad\text{equivalently}\qquad
 \liminf_{h\downarrow0}\frac1h\int_h^{2h} I(t)\,dt<1.             \tag{2}
$$

Fix a rational $0<\tau\le1/128$. Stop each path from $x$ at
the first date minimizing $2^{\tau j}T^j x$ over $j\ge0$.
Let $R_y$ be the natural density visiting $y$ strictly before
the stop and $V_y$ the natural density visiting it at or after
the stop. A start can contribute once to each event.
Write $\pi_y$ for the density stopping at $y$. For each $t>0$,
$Z_R(t,\cdot)$ and $Z_\pi(t,\cdot)$ have finite support and
sum zero. For an absolute $c>0$ we have
$$
 Z_\lambda(t,y)-Z_R(t,y)-Z_\pi(t,y)=0\qquad(y\le c/t).
$$
If there is an escaping orbit, then as $t\downarrow0$
$$
 A(t)=\sum_y|Z_\lambda(t,y)-Z_R(t,y)|
                  \gg \log\log(1/t).                            \tag{3}
$$
The implied constant may depend on the orbit and the tilt.

For the following comparison assume the finite-place rational
Subspace Theorem and the three integer checks of L14098.
For each $0.906311<p<1$ one can choose rational $0<\tau<1/128$
and $0.906311<q<p$ so that
$$
 \begin{aligned}
 \#\{y:\min(R_y,V_y)>t\}
     &\ll t^{-q}(1+\log(1/t))\qquad(0<t<1),\\
 \int_0^1 (A(t)+L(t))\,p t^{p-1}\,dt &<\infty,\\
 \frac1h\int_h^{2h}(A(t)+L(t))\,dt &= o(h^{-p})
                                      \qquad(h\downarrow0).
 \end{aligned}                                                   \tag{4}
$$

## What it says

Each marked escaping component contributes one to the signed
sum in (1). Each cyclic component contributes zero. An extra
cycle can contribute several entries to $L(t)$. The formulas
include ties at the threshold and allow both behaviors together.

The stop needs at most $(\log_2 x)/\tau$ steps for each start.
After subtracting both stopped counts the entire signed
escape count comes from $y>c/t$. The absolute error $A(t)$
uses only the subtraction of $Z_R$.
Even on the ordinary cycle the two local errors at one and two
have opposite signs at small thresholds. On escape, (3) shows
that the absolute errors must grow. In particular, a zero lower
limit for the average of $A$ on $[h,2h]$ divided by
$\log\log(1/h)$ would exclude escape.

## What it does not give

The support bound gives no cutoff on the sites to inspect.
The absolute estimate in (4) allows one persistent unit in the
signed sum. It proves neither inequality in (2) and is compatible
with (3).
The escape test from (3) alone leaves extra cycles untreated.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
separates the two behaviors by ranks of endpoint probabilities.
[[theory/models_computation/tao_power_rate/L14082_one_histogram_for_repetitions_and_meetings/_index|L14082]]
recovers a power sum over escaping components.
[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|L13905]]
bounds arrivals through competing odd parents with specified
clocks. Here all visits count regardless of date. Thresholding
their densities gives an integer for each threshold and permits
comparison with paths stopped before their eventual behavior
is known.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory and research pages and library cards. Terms
included “visitor density”, “parent densities”, “threshold
crossings”, “stopped paths”, “escaping component” and
$Z_\lambda$. The comparison concerns this corpus only.
There was no external literature search.

## Standing

Proved at tier 0. The threshold identity and stopped comparison
come from working arguments on visitor densities. Two readers
(Astra), separate from the card author, checked the arguments
on their stated inputs. The second read the first assessment.
Neither reading is claimed as independent of the original
writers or as a verification record.
The card author derived the graph count, the estimates for
the stopped paths and the obstruction in (3). The upstream
theorems and their integer checks are taken as inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the original head law and component masses.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
gives the limiting first site after adjoining one target.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positivity at sites prime to three.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
bounds strict arrivals from above and below. For (4) we
combine the fixed-duration grouping estimate from the
[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|L13905]]
proof with the stronger count of possible heads from the
zero-correction case of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
Only through that count does (4) use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
in fixed dimension, with library status claims checked, and
the three integer vector checks. The tilt need not be effective.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_proof|proof]]
check the first visit through the stop, the truncation after
the last merger and the distinction between an entering edge
and a cycle. In (4) count paths from the overlap only to the
first head. In (3) use the two ends of an odd step at the end
of a run of heads. No new finite computation is needed.

## Roadmap

An upper bound strictly less than one for the signed average
in (2) along a sequence approaching zero remains open. The
[[research/models_computation/tao_power_rate/meeting_time_densities|meeting time calculation]]
instead distinguishes cycles by their periods.
