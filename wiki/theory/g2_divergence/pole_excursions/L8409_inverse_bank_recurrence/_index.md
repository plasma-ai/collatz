---
name: theory/g2_divergence/pole_excursions/L8409_inverse_bank_recurrence
title: "Conditional inverse-bank recurrence and phase-height payment"
desc: "A finite-language occurrence consumer, finiteness of paid inverse words at a fixed positive target, and a necessary growing-height bound for late cycle references."
tags: []
sources: []
id: "L8409"
statement: "Every divergent positive shortcut 3x+1 orbit contains 110 infinitely often. Let a finite bank consist of literal positive inverse words, each paid at a specified actual target t with multiplier greater than P_t>=1. If every reachable strongly connected component with an internal zero edge in the bank-avoidance prefix automaton admits a potential h_j>=h_i+p*b-q on each internal bit-b edge, for positive integers p,q with 3^q<2^p, the actual divergent orbit contains a bank word after the target cuts and hence gives a strict delayed-template event. This is conditional on the bank, not a supplier of it. For any fixed x>0 and rho>0 there are only finitely many literal positive inverse words at x with multiplier greater than rho. If p=A/B<0 is a reduced negative rational cycle phase, H=B+abs(A), and beta=log_3(3/2), every integral inverse cycle factor ending at p has multiplier at most [H*(x+1)]^beta at positive endpoint x. At a divergent actual target this gives P_V/P_t<=[H*kappa(n)]^beta*P_t^(beta-1), so a finite phase palette has a finite target-cut payment horizon; a paid varying phase requires H>P_t^(1/beta-1)/kappa(n). This does not bound donor delay at a fixed early target or establish any paid inverse on the minimum source."
status: "proved"
tier: 0
depends_on: ["L3924", "L4676", "L8406"]
created: 2026-10-28T07:40:00Z
updated: 2026-10-31T21:28:12Z
---

# Conditional inverse-bank recurrence and phase-height payment

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Proof.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/recurrence_bounds|The complete proof separates the occurrence consumer from bank acquisition and proves the finite-reference restrictions]].

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies finite completion and the bound z_t+1<=kappa(n)P_t]]. [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 supplies divergent multiplier growth]].
[[theory/g2_divergence/pole_excursions/L8406_delayed_template_criterion/_index|L8406 supplies the exact delayed-template criterion for an actual bank-word occurrence]].
The fixed-target finiteness and rational phase guards are proved directly.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/evidence/_index|the finite automaton, ordinary inverse and rational-phase checks]].
The written argument carries the infinite quantifiers. The sign control
has a positive cycle with infinitely many paid inverse words, and the
multiplier-five height analogue supplies no occurrence theorem.
Standing is author-recorded, tier 0.

## Roadmap

The stated conditional consumer and bounds are closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/_index|The source-descent sketch retains the bank-acquisition gap and the full original payment]].
