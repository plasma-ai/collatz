---
name: theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes
desc: |
  In each dyadic interval choose one odd residue modulo a
  power of two and a bound on the number of changes there.
  A series in the two choices decides whether every label
  has a limiting law. On divergence even a binary frequency
  can oscillate from zero to one.
tags: []
sources: []
id: L14113
statement: |
  For the shortcut T on positive integers, in each interval
  I_a=[2^a,2^(a+1)), a>=0, prescribe one odd residue modulo
  2^d_a with d_a>=1 and an integer quota 0<=m_a<=2^a.
  Optionally prescribe also a unit residue modulo 3^e in
  each interval, with e fixed. An allowed set obeys all
  residues and quotas. Put t_a=2^(-d_a), delta_a=m_a/2^a,
  p_a=min(t_a,sqrt(t_a delta_a)). Sample uniformly through N.
  If sum p_a converges, every countable label f with allowed
  change set {x:f(x)!=f(Tx)} has a limiting law in total
  variation. For any allowed set the limsup probability as
  N tends to infinity of visiting it strictly before entry
  into [1,Y] tends to zero as Y tends to infinity.
  If sum p_a diverges, some such binary label has lower and
  upper means zero and one. There is one allowed set such
  that for every fixed Y>=1 and l>=1 the probability of
  visiting at least l distinct members strictly before
  entry into [1,Y] tends to one. Include time zero and
  use the whole path on no entry. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13790, L13806]
created: 2026-12-19T07:12:01Z
updated: 2026-12-19T07:12:01Z
---

# theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_proof|_proof]]: Count possible endpoints by exposing their next bits.
Estimate intersections of successful tests by comparing
the time left for a rise with the number of unexposed bits.

***

**The series depends on both the number of permitted changes
and the fraction of the interval in the prescribed binary class.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
In $I_a=[2^a,2^{a+1})$, $a\ge0$, prescribe one odd class
modulo $2^{d_a}$ and a quota $m_a$, with integers
$d_a\ge1$ and $0\le m_a\le2^a$. One may also prescribe a
unit class modulo $3^e$ in each interval with fixed $e\ge1$.
All classes, widths and quotas may vary independently.
An allowed set uses only those sites, at most $m_a$ in $I_a$.
Put
$$
 t_a=2^{-d_a},\qquad \delta_a=m_a/2^a,\qquad
 p_a=\min\{t_a,\sqrt{t_a\delta_a}\}.
$$
Sample uniformly through $N$. A label is a function on
positive integers with countable range. Its changes are
the sites $x$ where $f(x)\ne f(Tx)$.

* If $\sum_a p_a<\infty$, every label with allowed changes
  has a limiting law in total variation.
* On divergence some binary label with allowed changes
  has lower and upper means zero and one.

Count visits starting at time zero and strictly before
first entry into $[1,Y]$, using the whole path on no entry.

* On convergence, for each allowed set the upper limiting
  probability of a visit as $N\to\infty$ tends to zero as
  $Y\to\infty$.
* On divergence there is one allowed set such that for each
  fixed $Y\ge1$ and integer $l\ge1$, the probability of visits
  to at least $l$ distinct members tends to one as $N\to\infty$.

## What it says

With $m_a=2^a$ the series is $\sum_a 2^{-d_a}$.
Take $d_a=\lceil C\log_2 a\rceil$ at large $a$ with $C>0$.
For $C\le1$ even the set of all eligible sites has the
stated repeated visits. For $C>1$ the visit probability
vanishes in the indicated order of limits. With
$m_a=\lfloor 2^a/a^2\rfloor$ and
$d_a=\lceil C\log_2\ln a\rceil$ the boundary is $C=2$,
including oscillation at equality.

## Scope and comparison

The [[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|unrestricted criterion]]
uses only the quotas. Prescribing low bits also fixes
the next parity bits at each tested site. Several tests
can start at exactly the same height. The proof bounds
their joint probabilities even when these bits overlap.
The [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|joint local limit]]
asks for two arrival times and has a different weight.
The frequency test here gives no conclusion about
constancy of a label with no changes.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
bounds the tail within one progression.
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
supplies the occupation comparison, trials and combination
of separated intervals. The restart in that combination
uses [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] (3).

## How to verify

Check the count after fixing the next $d_a$ bits, the
probability of a second success before all those bits are
read, and the order of limits for visits.

## Roadmap

- [x] Allow arbitrary widths and coincident restart heights.
- [ ] Determine the criterion for a growing number of prescribed trits.
