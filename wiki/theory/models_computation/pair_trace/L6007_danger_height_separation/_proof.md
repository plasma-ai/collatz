---
name: theory/models_computation/pair_trace/L6007_danger_height_separation/_proof
desc: "Proof of L6007: Finite stopped danger visits and bounded stopped logarithmic height separate the cycle and divergence obstructions."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L6007_danger_height_separation/_proof

***

An alive even state in [m,2m) descends at the next step, so the
total number E_N of even danger visits is at most N. An odd state
in this interval does not descend. If O_N is unbounded, the ratio
of (O_N-E_N)/2 to 1+sqrt((O_N+E_N)/4) tends to infinity. If O_N
is finite, both counts are bounded and a finite constant exists.

Without nontrivial cycles, each stopped orbit either dies or is
nonperiodic. A nonperiodic positive integer orbit has distinct values,
so it visits the fixed finite interval [m,2m) only finitely often.
Conversely, the least state c of a nontrivial positive cycle is odd
and at least 3. It never descends below itself and is an odd danger
state on every traversal, in the unique dyadic interval containing c.
This is an all-interval equivalence: a small start whose eventual
cycle lies entirely above 2m need not violate its own danger law.

If there is no divergent orbit, every positive orbit is bounded:
an unbounded orbit could not repeat and would tend to infinity.
A finite collection of bounded stopped trajectories has bounded
logarithmic height mass. Conversely, a divergent orbit has a global
least integer c, attained at a finite time. This integer is at least
3, never descends, and its own logarithmic height tends to infinity.
Its term violates the height bound in its original interval. All
alive logarithms are nonnegative, so there is no cancellation.

Excluding both nontrivial cycles and divergent orbits gives convergence:
a bounded orbit eventually cycles, and the remaining positive cycle
is 1,2. The converse is immediate. No quantitative supplier in this
equivalence is proved unconditionally. The cycles 5,7,10 for 3x-1
and 13,33,83,208,104,52,26 for 5x+1 both force infinitely many odd
danger visits at their respective minima.
