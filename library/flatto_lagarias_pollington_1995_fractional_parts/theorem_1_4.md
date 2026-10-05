---
name: flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4
title: "Theorem 1.4: the spread bound 1/p for every ξ"
desc: |
  For coprime p > q ≥ 2 and every positive real ξ,
  lim sup {ξ(p/q)^n} − lim inf {ξ(p/q)^n} ≥ 1/p; for 3/2 this is the 1/3
  spread of displays (1.1)–(1.2), valid for all ξ > 0, as printed.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-05T06:03:24Z
---

# Theorem 1.4: the spread bound 1/p for every ξ

[[flatto_lagarias_pollington_1995_fractional_parts/_index|Source digest]]

***

## Statement

Let p > q ≥ 2 be relatively prime integers. Then for all positive real ξ

    (1.11)    lim sup_{n→∞} {ξ(p/q)^n} − lim inf_{n→∞} {ξ(p/q)^n} ≥ 1/p.

This is page 129, transcribed from the page image; the paper calls it
"the most significant result of this paper". Page 129 draws the
consequence that any interval containing all {ξ(p/q)^n} for n ≥ 0 has
length at least 1/p, which yields display (1.2) of page 125,
lim sup {ξ(3/2)^n} − lim inf {ξ(3/2)^n} ≥ 1/3 for all real ξ > 0, whose
case ξ = 1 is display (1.1). Page 125 notes that a strict bound > 1/2 for
ξ = 1 would settle Vijayaraghavan's question about limit points of
(3/2)^n (mod 1) in [0, 1/2) and [1/2, 1), and that this remains
unsettled. Page 129 also defines
Ω(θ) := inf_{ξ>0} (lim sup {ξθ^n} − lim inf {ξθ^n}), where Tijdeman's
construction gives Ω(θ) ≤ 1/(θ − 1) (display (1.12)); page 130 draws
Ω(p/q) ≤ q/(p − q) against Ω(p/q) ≥ 1/p here, the ratio bounded for
q = 2 and approaching 2 as p → ∞, and recalls Ω(θ) = 0 for θ the square
of a totally real Pisot number.

## Proof and use

**Read status: claims checked; proof not verified.** Page 129 describes
the proof: for t = 1/p, property (C) (emptiness of Z_{p/q}(s, s + 1/p))
holds for a dense set of s in [0, 1 − 1/p], by Theorem 1.1 and a detailed
analysis of the iteration of linear mod one transformations (Section 3,
not read); the same methods verify (C) for specific intervals by a
finite computation, and Corollary 1.4a records Z_{3/2}(s, s + 1/3) = ∅
for s = 0, 1/6, 1/3, 1/2 and 2/3, the case s = 0 being Pollington 1978.

The corpus records this theorem as an all-points statement that does not
transport.
[[../math/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|The mahler_sparse_decoupling lead]]
names it the all-points spread theorem and files it as not transporting
because its conclusion is archimedean oscillation while the horn needs
2-adic depth at sparse times;
[[../math/research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]
names the 1/3 corridor as a published row its schema does not improve;
[[../math/research/spine_potential/g2_prime_top_density_kill_l528/routes/seed_support_end_to_end_map/_index|seed_support_end_to_end_map]]
records that the oscillation results do not transfer to its lacunary
staircase, whose steps multiply by 9/8 or 27/16 rather than by a fixed
p/q at every step. Caution: the theorem quantifies over every real ξ > 0
but over the full orbit ξ(p/q)^n, n ≥ 0, with one ratio; it says nothing
about subsequences, variable ratios, 2-adic digits or integer seeds.
