---
name: research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness
desc: |
  Open door: does the level-2 barrier survive enrichment by the
  local per-class cap (viii)? M*'s per-class window counts have
  never been checked against (viii); a violation would demand a
  hardened witness, a pass would close level 2 at the enriched
  grade for this witness. Companion to L88's R-d door, which owns
  the general enrichment question.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/realization/level2_density_barrier_l89/doors/enriched_level2_witness

[[research/g2_divergence/realization/level2_density_barrier_l89/doors/_index|..]]

***

**Status: open.**

**The question.** The class axiom list this barrier closes is the frozen
(i)-(vii). The local per-class cap (viii) -- f_a(x) - f_a(x - 9) <= 1 for
every class a mod 9 -- is a true, class-blind, transportable fact of
every integer model that is provably NOT entailed by (i)-(vii)
([[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]'s
level-1 witness violates it). Does M* satisfy (viii)? Nobody has
checked.

**The two outcomes.** If M* satisfies (viii) (root size 907 spreads
sizes; odd children land at rational sizes with denominator powers of 3,
so distance-1 same-class pairs are not obviously forced the way L88's
shunt-ray collision is), the level-2 density barrier holds over
(i)-(viii) for free -- an enrichment upgrade with no new construction.
If M* violates it, the level-2 barrier needs a hardened witness: either
a different root size or schedule breaking the collisions, or the
conclusion that (viii) genuinely restores certification power at
level 2 -- which would be a result-grade missing-ingredient candidate.

**Concrete first move.** Enumerate M* to a size horizon, bucket elements
by class mod 9, and scan every length-9 window per class for occupancy
>= 2 -- a finite, exact computation on the existing evidence
infrastructure (the fragment enumerator in
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]'s
`evidence/main.py`). Any
collision found settles the question negatively at once (refutation-probative in
the cheap direction); a clean scan to a deep horizon motivates attempting the
general proof over the recursive structure of the unfolding. The general
enrichment program -- which axiom lists synthetic witnesses must survive --
lives behind
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/rd_enriched_realization/_index|L88's
R-d enrichment door]].
