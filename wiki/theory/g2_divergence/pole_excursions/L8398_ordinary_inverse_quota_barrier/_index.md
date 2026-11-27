---
name: theory/g2_divergence/pole_excursions/L8398_ordinary_inverse_quota_barrier
title: "Ordinary full-depth sources defeat every fixed extra inverse quota"
desc: "Ordinary full-depth sources defeat every fixed extra inverse quota."
tags: []
sources: []
id: "L8398"
statement: "For every r,M>=1 there exists a positive integer n divisible by 3^M whose actual parity word is (110)^r followed by only even steps until 1. At every future time s its full envelope D_n(s)=max_(v>=0)(3v2(T^(s+v)(n)+1)-2v) is at most 6. At every t<=3r, P_n(t)>=1 and the maximum ordinary inverse multiplier at T^t(n) over all finite words with at most O_n(t)+M odd divisions is exactly P_n(t), with no length or even-step bound. Also P_n(3r)=(9/8)^r. All these sources converge; the result imposes no all-future multiplier floor and does not refute adaptive unbounded inverses or L528."
status: "proved"
tier: 0
depends_on: ["L8397"]
created: "2026-10-28T00:20:00Z"
updated: 2026-10-28T00:28:46Z
---

# Ordinary full-depth sources defeat every fixed extra inverse quota

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** For every r,M>=1 there exists a positive integer n divisible by 3^M whose actual parity word is (110)^r followed by only even steps until 1. At every future time s its full envelope D_n(s)=max_(v>=0)(3v2(T^(s+v)(n)+1)-2v) is at most 6. At every t<=3r, P_n(t)>=1 and the maximum ordinary inverse multiplier at T^t(n) over all finite words with at most O_n(t)+M odd divisions is exactly P_n(t), with no length or even-step bound. Also P_n(3r)=(9/8)^r. All these sources converge; the result imposes no all-future multiplier floor and does not refute adaptive unbounded inverses or L528.

**Standing.** Author-recorded proof, tier 0. No independent review, Lean
warrant, or proof of L528 is claimed. The finite and formal scopes in the
statement are essential.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/shadow_quota|The complete proof is in the section “Ordinary sources that exhaust any fixed extra quota” and its following deductions]]. Choose n=(2^k-5(9^r-8^r))/3^(2r) with the displayed ternary congruence for k. This gives an actual complete prefix and a known full future. Ternary guard agreement with L8397 proves the quota optimum at every prefix cut.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8397_periodic_zero_shadow_optimum/_index|L8397 bounds every admissible formal inverse at the congruent zero shadow]].

## How to verify

Read the complete argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/_index|the exact evidence contract]]. The owned main.py reruns the declared arithmetic and finite
certificates. The written reductions carry all-length and all-parameter
quantifiers; successful finite examples alone do not supply those reductions.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|The source-descent sketch retains the missing actual-source occurrence link]].
