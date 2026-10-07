---
name: research/g0_cycles/face_b_idempotent_types_l168/doors/single_orbit_hypothesis
desc: |
  Door (open): the restated single-orbit Face-B hypothesis — no
  nonneg-drift idempotent type realized with unbounded multiplicity
  within one orbit. Not refuted; not provable from the type
  combinatorics alone (the uniform bound is false). A proof must
  derive per-orbit finiteness from convergence itself, non-uniformly,
  consuming order/positivity clauses. The measurable tripwire:
  super-null concentration of a fixed type in random orbits at
  kappa >= 6; none observed.
tags: []
sources: []
status: open
created: 2026-07-23T18:00:00Z
updated: 2026-10-07T20:59:13Z
---

# research/g0_cycles/face_b_idempotent_types_l168/doors/single_orbit_hypothesis

[[research/g0_cycles/face_b_idempotent_types_l168/doors/_index|..]]

***

**Status: open.**

**The target.** The restated Face-B hypothesis itself: no
idempotent run-type with per-realization drift >= 0 is realized
with unbounded multiplicity within a single integer orbit. A
divergent orbit would have infinitely many windows; if some fixed
nonneg-drift idempotent type had to recur unboundedly in it, a
finiteness theorem for such recurrences would exclude divergence
along the factorization-forest route. The hypothesis is untouched
by the claim's refutation — Corollary 4 kills only its
orbit-UNIFORM strengthening.

**The shape a proof is forced into.** Two constraints from the
claim page: the first proved (Lemma 3, Corollary 4), the second a
structural observation backed by the proved twin anchor and the
measured twin mirror. First, non-uniformity: for kappa >= 4 the
anchor type epsilon_kappa reaches multiplicity at least
b - 2^{kappa-2} + 1 in orbit(2^b - 1), so no bound depending only
on the type can work; per-orbit finiteness must come from the
orbit's own convergence — which makes the hypothesis circular as a
route to convergence unless the finiteness is derived for divergent
orbits specifically, from some other resource. Second,
order-sensitivity: the congruence components of the type are
sign-blind, the 3n-1 twin climb reproducing the anchor's
multiplicities exactly at the twin type (1, 1, 1, +) (see the
congruence_skeleton door), so the load-bearing step must consume
per-realization drift or positivity data, not the residue
skeleton.

**The measurable tripwire.** What would move the verdict without a
proof: a fixed type at kappa >= 6 whose median per-orbit
multiplicity in RANDOM orbits grows with the start size —
super-null concentration — would be a divergence-adjacent signal.
The measurements show the opposite: across seeded random odd
starts (b in {64, 128, 256}) at kappa = 6, per-orbit maxima have
median <= 1 and maximum 2, every type reaching multiplicity 2 is
the climb type epsilon_6 itself, and aggregate counts at b = 64
sit within a factor 2 of the exact i.i.d.-parity null. The evidence
re-runs this slice deterministically; scaling the sample (larger b,
more orbits, longer window caps) is mechanical.
