---
name: research/spine_potential/no_divergent_orbit_l529/leads/eff_family
desc: |
  Reformulation lead (stronger direction): the effective family
  L529-eff(f) — for all n, max_k T^k(n) <= f(n) — has a Pi01
  decidable matrix (pigeonhole within f(n)+1 steps), and PA-provable
  L529 yields a provably-total excursion bound. Axiom-level proofs of
  any L529-eff(f) are impossible by the ghost family; any bound's
  proof must consume carry data. The converse bridge is
  conjecture-shaped; a shelf lead, not itself an attack target.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T20:16:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/eff_family

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Status: open (reformulation lead; tier-0).**

**The family.** For a total computable `f`, `L529-eff(f)`: every positive
orbit satisfies `max_k T^k(n) <= f(n)`. Each instance is STRONGER than
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] (implication direction: stronger; any single instance kills
divergence outright), and its matrix is Pi01-decidable: an orbit confined
to `[1, f(n)]` repeats within `f(n) + 1` steps, so each instance is a
bounded search. Provability pricing: a PA-proof of L529 yields a
provably-total excursion bound (the family is where proof-theoretic tools
would dock).

**Bridge obligation.** The converse (L529 implies some effective instance)
is conjecture-shaped and REAL — divergence-free does not effectivize for
free; the bridge is the whole price, per the reformulation contract.

**Lens.** Sign-site: an axiom-level (class-uniform) proof of any
`L529-eff(f)` is impossible — the ghost family of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]](d) realizes divergent rays against every counting axiom set with
u-dependent constants — so any instance's proof must consume carry data
(where the +1 enters is the instance proof's obligation, not the
family's). Twin: instances transport with the carry negated; nothing here
consumes the sign yet.

**What would sharpen it.** A candidate f with a mechanism (e.g. from a
record-structure bound) — or a proof-theoretic consumer that prices the
family's strength (which f a given fragment can even state).
