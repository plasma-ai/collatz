---
name: research/g2_divergence/b2/ghost_ray_divergence_l34/doors/uniform_robustness
desc: |
  Walled door: the original form of part (d), claiming the u-driven
  ghost constructions stay class-A members with constants UNIFORM
  over the driving word u. Refuted by exact counterexample
  u = 0^7 1^12 (expansion ratio 3^12/2^19 ~ 1.0136): 3,689 ray
  points of size <= 10^4 against the uniform budget's 1,000. The
  wall is the proof's count: the ray's Theta_u(log N) point count
  has constants unbounded as the ratio approaches 1, and zeros-first
  words breach any fixed budget at an explicit N.
tags: []
sources: []
status: walled
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T21:02:35Z
---

# research/g2_divergence/b2/ghost_ray_divergence_l34/doors/uniform_robustness

[[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/_index|..]]

***

**Status: walled** (by exact counterexample; the brick is the counting
computation in [_proof.md](../../../../../../theory/g2_divergence/b2/L34_ghost_ray_divergence/_proof.md) part (d), and the
counterexample is re-run as a negative control in
`evidence/main.py`).

**The approach.** Part (d)'s original form claimed robustness with
uniform constants: for every expanding word u (3^a > 2^p), adjoining
the u-driven ghost ray to the genuine map would give a class-A member
within one fixed budget -- e.g. the (10, 1, 12) of part (a). Had it
held, the witness family would carry a single set of constants across
every expanding periodic itinerary, making the no-go quantitatively
uniform.

**The wall.** The claim is false, and not marginally. The number of
u-ray points of size <= N is Theta_u(log N), between about log N /
log(3^a 2^(-p)) and p log N / log(3^a 2^(-p)): the denominator is the
per-block expansion, and as 3^a / 2^p -> 1+ (words that barely expand)
both constants blow up without bound while the ray still diverges.
Concretely, u = 0^7 1^12 has expansion ratio 531441/524288 ~ 1.0136 and
its ray puts 3,689 points below 10^4 -- 3.7 times the uniform Ax1 budget
C0 N^(1/2) = 1,000 at that N. The breach is confined to moderate N: the
count grows like log N and the budget like N^(1/2), so at N = 10^6 the
count, 9,922, is back under the budget of 10,000. Each fixed word is
therefore a member with its own constants; what fails is one budget for
all words. No repair inside Ax1-Ax3 can save uniformity: the axioms
budget N^(1/2) slack, the ray needs Theta_u(log N) with an unbounded
constant, and for any proposed uniform constant C there is a word whose
ray breaches C N^(1/2) at explicitly computable N. The repaired,
u-dependent form is what the claim asserts, with the u = (1, 1, 0)
instance carrying the explicit constants (60, 1, 60).

**What survives the wall.** The construction itself: every expanding
periodic itinerary is realized by a divergent ghost ray inside class A,
just with its own constants. Part (c)'s no-go needs only the single
member S* of part (a); part (d) shows the divergent shape is not special
to the itinerary 1^k, and membership, not uniformity, is what it
carries. The blow-up is also information: it measures how expensively
class A accommodates near-neutral itineraries, the same boundary that
the O(1)-slack tightening question (a door on the two-track witness
claim, L49) probes from the other side.
