---
name: theory/wall/drift/L111_superlog_crash_exclusion/_proof
desc: |
  Proof of L111 (super-logarithmic crash exclusion): (i) by
  inserting k_p <= p into the L63 display; (ii) by dividing by
  log p and a rational-pivot contradiction argument for the
  exclusion; (iii) by specializing (ii); (iv) scope inherited from
  L63's distinctness-only hypotheses, with the fence exhibited.
tags: []
sources: []
created: 2026-07-23T20:20:00Z
updated: 2026-09-18T21:00:00Z
---

# theory/wall/drift/L111_superlog_crash_exclusion/_proof

[[theory/wall/drift/L111_superlog_crash_exclusion/_index|..]]

***

All content is rearrangement of the display of
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]: on any divergent
positive orbit (distinct values suffice) and any cut p with
k_p >= 1,

D_p >= -(log n_0 + 1/2 + (1/6) log k_p)/log 6,

and D_p >= -(log n_0)/log 6 outright while k_p = 0 (L63(i) with an
empty product).

## (i) Floor in p

For cuts with k_p >= 1: the odd steps are among the first p steps,
so k_p <= p, and log is monotone, so log k_p <= log p; insert into
the display. For cuts with k_p = 0: the outright floor
-(log n_0)/log 6 is at least the displayed bound, since
1/2 + (1/6) log p >= 0 for p >= 1. QED (i).

## (ii) Liminf threshold and exclusion

Divide (i) by log p (positive for p >= 2):

D_p / log p >= -1/(6 log 6) - (log n_0 + 1/2)/(log 6 * log p),

and the second term tends to 0 as p -> inf, giving
liminf D_p/log p >= -1/(6 log 6).

Exclusion: suppose the golden-mean word w has
liminf D_p(w)/log p = L < -1/(6 log 6) and some divergent positive
orbit with initial value n_0 realizes w (so D_p = D_p(w) at every
p). Pick a rational c with L < c < -1/(6 log 6) -- such c exists
whether L is finite or -inf; at L = -inf any rational
c < -1/(6 log 6) serves. By the liminf, infinitely many p have
D_p(w) < c log p; combined with (i), at those p

(c + 1/(6 log 6)) log p >= -(log n_0 + 1/2)/log 6.

The left side tends to -inf along them (c + 1/(6 log 6) < 0) while
the right side is a constant independent of p -- contradiction.
QED (ii).

## (iii) Super-logarithmic exclusion

D_p(w)/log p -> -inf implies liminf D_p(w)/log p = -inf <
-1/(6 log 6); apply (ii). For the named examples: (-c p)/log p,
(-p/log p)/log p, (-p^eps)/log p, and (-(log p)^2)/log p all tend
to -inf. QED (iii).

## (iv) Scope and the fence

Divergence enters the chain only through distinct values (the
value-repeat dichotomy, L29 terrain, consumed inside L63(ii)), so
(i)-(iii) hold verbatim for any non-eventually-periodic positive
orbit.

Non-exclusion within a bounded offset of the threshold: the floor
(i) itself permits the profile
D_p = -(log n_0 + 1/2 + (1/6) log p)/log 6, whose
D_p/log p -> -1/(6 log 6), for every n_0. Since the constant term
scales with log n_0, any fixed offset below the threshold line is
absorbed by a large enough n_0: if a word w has
D_p(w) >= -(1/(6 log 6)) log p - K for every p >= 1, then for every
n_0 with (log n_0 + 1/2)/log 6 >= K the right side of (i) is
-(1/(6 log 6)) log p - (log n_0 + 1/2)/log 6 <= D_p(w) at every
p >= 1, so D_p(w) satisfies (i) and no word-intrinsic contradiction
arises for such a word from this bound alone. The argument says
nothing about a threshold word whose offset below the line is
unbounded, and nothing above the threshold is claimed realizable.
QED (iv).
