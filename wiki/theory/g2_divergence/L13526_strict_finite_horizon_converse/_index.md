---
name: theory/g2_divergence/L13526_strict_finite_horizon_converse
desc: |
  The converse of clause (a) of L13524: if no orbit is unbounded, is the
  strict count N_kappa(X) of L13524 o(X) for every kappa? Open. On the
  preprint statements behind L13524 and L13525 it holds exactly when no
  number below a cycle other than that of 1 falls into that cycle, and
  boundedness alone gives no such comparison. A counterexample would
  need a cycle other than that of 1.
tags: []
sources: []
id: L13526
statement: |
  C is the ordinary map on the positive integers: C(n) = n/2 for even n
  and 3n + 1 for odd n; log is the natural logarithm. For real
  kappa > 0 and X >= 1, N_kappa(X) is the number of integers
  1 <= n <= X for which there are an integer 0 <= s <= 10.46 log n and
  y = C^s(n) >= 3 with C^k(y) > y for every integer
  1 <= k <= kappa log n, as in L13524. If no orbit of C is unbounded,
  then N_kappa(X)/X tends to 0 as X tends to infinity, for every
  kappa > 0. [map: C]
status: open
depends_on: []
created: 2026-12-01T09:39:16Z
updated: 2026-12-01T09:39:16Z
---

# theory/g2_divergence/L13526_strict_finite_horizon_converse

[[theory/g2_divergence/_index|..]]

***

## Significance

[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|Clause (a) of L13524]]
says that the strict count `N_kappa(X)`, if it is `o(X)` along one
sequence, excludes unbounded orbits. This claim is its converse. With
it, the smallness of the strict count would be equivalent to the
absence of unbounded orbits, as
[[theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525]]
makes the smallness of the weak count equivalent to the whole
conjecture. Without it, the strict count may also see cycles.

## Known partial results

All three are conditional on the preprint statements that L13524 and
L13525 name: Theorem 1.3 of Lau's preprint, Theorem 3.7 of Inselmann's
paper and Theorem 1.3 of Allikvere's preprint.

- **If every orbit reaches 1, the claim holds.** Then
  `N_kappa <= N'_kappa = o(X)` by L13525.
- **The exact condition.** Suppose no orbit is unbounded. Then
  `N_kappa(X) = o(X)` for every `kappa` exactly when there is no
  integer y, not divisible by 3, that is smaller than every term of a
  cycle other than `{1, 2, 4}` and whose orbit enters that cycle.
  *If there is such a y:* the least term z of its orbit comes before
  the cycle and is taken once, so `C^k(z) > z` for every `k >= 1`; it
  is at least 3 and not divisible by 3. Lau's theorem then sends a
  positive proportion of all starts through z within the clock, as in
  the proof of clause (a) of L13524, and `N_kappa(X) >= c X`.
  *If there is none:* the proof of L13525 applies with one change. The
  values on the orbits of `1, ..., B` form a finite set, since every
  orbit is bounded. A value `y >= 3` in it that is not divisible by 3
  reaches a value at most y: on a cycle it returns to itself, and
  before a cycle it would otherwise be below every term of the cycle
  it enters. A value divisible by 3 is reached only from its
  doublings, which are `O(log X)` starts.
- **A bound on the height alone does not give the condition.**
  Boundedness makes every orbit eventually periodic. It gives no
  comparison between the terms of an orbit before its cycle and the
  terms of the cycle.

## Current standing

Open. The claim follows from the absence of cycles other than that of
1, which is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
itself open. A counterexample to the claim would need such a cycle,
with a smaller number that falls into it. The partial results above are
author-recorded and were first written by an adversarial reading of
L13524's converses on 2026-12-01; they are not a filed review.

## Roadmap

Either derive the condition on cycles from the absence of unbounded
orbits, or show by an example on a related map that it can fail: a map
of the same kind with a cycle and a smaller number in its basin. For
the map with `3n - 1` the cycle of 5 has least term 5 and the cycle of
17 has least term 17, and the starts below them that reach them would
decide the analogous question there.
