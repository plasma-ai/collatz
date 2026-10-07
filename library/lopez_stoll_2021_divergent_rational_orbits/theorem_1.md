---
name: lopez_stoll_2021_divergent_rational_orbits/theorem_1
title: "Theorem 1: the lower limit of h/ℓ on a divergent Q_odd trajectory"
desc: |
  If the T-trajectory of some ζ ∈ Q_odd is divergent (its orbit is an
  infinite set), then liminf h/ℓ = ln 2/ln 3, h the number of 1's among
  the first ℓ letters of the parity vector of ζ; display (14) prints an
  underlined lim, a lower limit. Unrefereed; the proof is audited and
  disputed in the corpus.
tags: []
sources: []
created: 2026-09-09T18:01:13Z
updated: 2026-10-07T19:35:41Z
---

# Theorem 1: the lower limit of h/ℓ on a divergent Q_odd trajectory

[[lopez_stoll_2021_divergent_rational_orbits/_index|Source digest]]

***

## Statement

Setting (pages 1–6). T(x) = x/2 for even x and (3x + 1)/2 for odd x on
Z_2; Q_odd is the set of rational 2-adic integers (odd denominators); the
parity vector v = v_0 v_1 … of ζ has v_k = T^k(ζ) mod 2, and h = h(ℓ) is
the number of 1's among v_0, …, v_{ℓ−1}. Page 5 recalls Lagarias's
relation (2.31): a divergent integer trajectory satisfies

    liminf h/ℓ ≥ ln 2/ln 3,                                          (12)

and page 6 Monks–Yazinski's Theorem 2.7 b: the same holds for every
ζ ∈ Q_odd with divergent trajectory, so that liminf h/ℓ < ln 2/ln 3
(display (13)) forces ζ ∉ Q_odd or a finite orbit. "Our main result is a
constraint stronger than (12)":

**Theorem 1** (page 6). Let ζ ∈ Q_odd have a divergent trajectory,
meaning that its orbit O(ζ) is an infinite set. Then

    liminf h/ℓ = ln 2/ln 3,                                          (14)

with h = h(ℓ) the count of 1's among the first ℓ letters of ζ's parity
vector v.

The limit symbols in (12), (13), (14) and in the abstract are printed as
lim with an underline, the lower limit; the text layer drops the
underline. The abstract states the same content as: Φ maps aperiodic
x ∈ Z_2 to aperiodic 2-adic integers provided liminf h/ℓ > ln 2/ln 3,
"with the following constraint: if there is a rational 2-adic integer
with a non-cyclic trajectory, then necessarily" liminf h/ℓ = ln 2/ln 3.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
displays (12)–(14) were read on the page images of pages 5–6. The proof
(Section 6, pages 26–30) treats the aperiodic parity word v of ζ: if
liminf h/ℓ > ln 2/ln 3, Lemma 23 gives an existing real limit
Φ_R(v) < −1, Lemma 26 gives accumulation points of its orbit, "which
implies Φ_R(v) ∉ Q_odd. From (15) and (16) it follows that the 2-adic
Φ(v) is aperiodic"; if liminf h/ℓ < ln 2/ln 3, Monks–Yazinski's Theorem
2.7 b gives Φ(v) ∉ Q_odd (page 29). The ≥ half of the equality is thus
the published bound; the novel content is the exclusion of the strict >
branch.

In the corpus the theorem is carried at manuscript standing and never
imported.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|L528's lopez_stoll_criticality_import route]]
(dead) audited the proof and records a break at the bridge from
Φ_R(v) ∉ Q_odd to the aperiodicity of Φ(v) through displays (15)–(16),
whose page-7 justification reads "If Φ_R(v) is an irrational number,
then the inverse limit lim← Φ_R(v) is a 2-adic integer which is
aperiodic, because the irrational Φ_R(v) does not admit an eventually
periodic 2-adic expansion"; the route states that the theorem itself is
not disproved.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/_index|L528's gap_b_parity_bit_event route]]
(section T15) reaches the same verdict through the auxiliary Result 4
and keeps the strictly-supercritical branch live, with Monks–Yazinski's
≥ as the published frontier;
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/published_frontier_baseline/_index|the published_frontier_baseline lead]]
lists the statement as the unpublished row of its ones-ratio inventory.
Cautions: the print asserts a lower limit, not a limit; the hypothesis
is a divergent trajectory of a rational 2-adic integer, so nothing is
asserted about irrational 2-adic integers; and this card neither
verifies the proof nor adjudicates the corpus's refutation of it.
