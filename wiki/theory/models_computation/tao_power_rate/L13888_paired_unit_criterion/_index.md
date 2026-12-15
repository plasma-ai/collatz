---
name: theory/models_computation/tao_power_rate/L13888_paired_unit_criterion
desc: |
  Every component missing one contains two adjacent optimal units
  with a prescribed arithmetic form. For convergence it suffices
  that every positive start congruent to 13 or 25 modulo 36 have
  a smaller positive synchronized partner prime to three.
tags: []
sources: []
id: L13888
statement: |
  Use positive shortcut T. Synchronization requires the same endpoint
  and odd count at the same time. A unit is a positive odd integer
  prime to three. A unit u improves v if 2^a u < 2^b v synchronize
  for some a,b >= 0. For n > 0 prime to three let q=12n+1 and p be
  16n+1 for n=1 mod 3 or 64n+5 for n=2 mod 3. Each component missing
  one contains such a pair with neither member admitting improvement,
  infinitely many distinct pairs on escape. Positive convergence is
  equivalent to improvement of at least one member for each n. It is
  also equivalent to each q having a positive synchronized partner
  smaller than q and prime to three.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T08:22:07Z
updated: 2026-12-15T08:42:40Z
---

# theory/models_computation/tao_power_rate/L13888_paired_unit_criterion

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_proof|_proof]]: Attain an optimal unit in each missed component. Moving to a
preceding optimum decreases an integer weight unless the step
selects the prescribed pair.

***

**A single pair of adjacent odd sites must resist every improvement
if a component misses one.** The later site lies in one of two
residue classes modulo 36.

## Statement

Use the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $J_t(x)$ count odd departures in the first $t$ steps, excluding
the endpoint. Two starts $v,w$ synchronize if for some $t\ge0$
$$
 T^t v=T^t w,\qquad J_t(v)=J_t(w).
$$
A unit is a positive odd integer prime to three. A unit $u$ improves
a unit $v$ if, for some integers $a,b\ge0$, the starts $2^a u,2^b v$
synchronize and $2^a u<2^b v$. A unit is optimal if no unit improves
it. A component is a class under eventual meeting with arbitrary
time offsets.

For each positive integer $n$ prime to three let
$$
 q=12n+1,\qquad
 p=\begin{cases}
 16n+1 & n\equiv1\pmod3,\\
 64n+5 & n\equiv2\pmod3.
 \end{cases}
$$
The next odd site after $p$ is $q$. Every component missing one
contains such a pair with both units optimal. A component without
repetitions contains infinitely many distinct such pairs.

The following statements are equivalent.

1. Every positive integer reaches one.
2. For each such $n$ some positive $w<q$ prime to three synchronizes
   with $q$. Here $w$ may be even.
3. For each such $n$ at least one of $p,q$ admits an improvement.

## What it says

The second test uses just the starts $q\equiv13,25\pmod{36}$.
It requires no initial scaling and any strict decrease suffices.
The third permits independent initial delays on the two sides.
It allows the successful comparison at either end of the specified
odd edge.

## What it does not give

The existence of an improvement for every pair remains open.
One improvement at a particular pair does not prove convergence
of its component. Neither optimal unit has to lie on a cycle.

## Comparison

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
gives permanent unit maxima by odd level.
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|L13829]]
compares the labels of consecutive optima and studies their records.
The extra step here is a positive integer weight selecting a direct
edge with the two specified arithmetic forms.
[[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_index|L13883]]
uses partners less than half as large on another progression and
transports success along a sequence of indices. The unscaled test
here requires only a strict saving, with the partner prime to three.

## Standing

Proved, tier 0. The proof includes the fixed-source comparison and
attainment arguments. It uses no numerical verification range.

## How to verify

Check the bounded depth of first improvements separately for
nonrepeating and eventually periodic paths. In the weight argument
check that both first odd steps have been made before comparing
the clocks. For a negative gap compare the odd part of $q-1$ with
three times the preceding optimum.

## Roadmap

The [[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_proof|proof]]
establishes the simultaneous assertion and both equivalences.
The remaining question is how to force a single strict improvement
on at least one side of every specified pair.
