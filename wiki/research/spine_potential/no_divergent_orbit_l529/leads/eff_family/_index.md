---
name: research/spine_potential/no_divergent_orbit_l529/leads/eff_family
desc: |
  Reformulation lead (stronger direction): the effective family
  L529-eff(f) — for all n, max_k T^k(n) <= f(n) — is Pi01 with a
  decidable matrix (pigeonhole within f(n)+1 steps), and PA-provable
  L529 yields a provably-total excursion bound. Axiom-level proofs of
  any L529-eff(f) are impossible by the ghost family; any bound's
  proof must consume carry data. L529 implies the instance for the
  orbit-maximum f, so the price lies in an f given with a mechanism
  or proved total; a shelf lead, not itself an attack target.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T20:16:00Z
updated: 2026-10-07T20:53:26Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/eff_family

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Status: open (reformulation lead; tier-0).**

**The family.** For a total computable `f`, `L529-eff(f)`: every positive
orbit satisfies `max_k T^k(n) <= f(n)`. Each instance is STRONGER than
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] (implication direction: stronger; any single instance kills
divergence outright), and each instance is a Pi01 sentence with a
decidable matrix: an orbit confined to `[1, f(n)]` repeats within
`f(n) + 1` steps, so checking one n is a bounded search. Provability
pricing: a PA-proof of L529 yields a provably-total excursion bound (the
family is where proof-theoretic tools would dock).

**Bridge obligation.** The converse (L529 implies some effective
instance) holds outright: a positive orbit that does not diverge returns
infinitely often below some bound, so it repeats and is eventually
periodic; under L529 the orbit maximum `f(n) = max_k T^k(n)`, computed
by iterating to the first repeat, is therefore total computable, and
`L529-eff(f)` holds for it. So L529 is equivalent to the existence of
an effective instance, and the bridge carries no price by itself; the
price sits in an `f` given in advance with a mechanism, or one whose
totality a named theory proves (the PA pricing above).

**Lens.** Sign-site: an axiom-level (class-uniform) proof of any
`L529-eff(f)` is impossible — the ghost ray of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]](c) is a
class-A member (axioms Ax1–Ax3) with divergent ghost orbits, robust to
every expanding cyclic itinerary by L34(d) with u-dependent constants —
so any instance's proof must consume carry data
(where the +1 enters is the instance proof's obligation, not the
family's). Twin: instances transport with the carry negated; nothing here
consumes the sign yet.

**What would sharpen it.** A candidate f with a mechanism (e.g. from a
record-structure bound) — or a proof-theoretic consumer that prices the
family's strength (which f a given fragment can even state).
