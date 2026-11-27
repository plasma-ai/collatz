---
name: theory/g2_divergence/pole_excursions/L8405_template_height_bounds
title: "Finite self-template horizon and delayed-source height bounds"
desc: "A sublinear self-template gain bound and necessary height and lag bounds for delayed strict inverse templates."
tags: []
sources: []
id: "L8405"
statement: "For shortcut 3x+1 put beta=log2(3/2). If a positive integer x follows a word V of length L>0 and gain P_V>1, and F_V^(-1)(x) is integral, then its positive inverse is m=x-k*2^L with integer k>=1; hence 2^L<x and P_V<x^beta. For a divergent ordinary source z_t with A_t counting odd inputs before t, P_t=3^A_t/2^t and finite kappa=lim (z_t+1)/P_t, a strict self-template of gain P_V>P_t at a cut with P_t>=1 requires z_t^(1-beta)<kappa, so only finitely many cuts can admit one. Every sufficiently late strict delayed template V=W[s,u), t<s<u, integral at z_t and with P_V>P_t, satisfies z_s>((z_t+1)/kappa)^(1/beta) and s-t>((1-beta)/beta^2)*log2(z_t+1)-log2(kappa)/beta^2. No occurrence theorem is asserted."
status: "proved"
tier: 0
depends_on: ["L3924"]
created: 2026-10-28T05:20:00Z
updated: 2026-10-31T21:28:12Z
---

# Finite self-template horizon and delayed-source height bounds

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** For shortcut 3x+1 put beta=log2(3/2). If a positive integer x follows a word V of length L>0 and gain P_V>1, and F_V^(-1)(x) is integral, then its positive inverse is m=x-k*2^L with integer k>=1; hence 2^L<x and P_V<x^beta. For a divergent ordinary source z_t with A_t counting odd inputs before t, P_t=3^A_t/2^t and finite kappa=lim (z_t+1)/P_t, a strict self-template of gain P_V>P_t at a cut with P_t>=1 requires z_t^(1-beta)<kappa, so only finitely many cuts can admit one. Every sufficiently late strict delayed template V=W[s,u), t<s<u, integral at z_t and with P_V>P_t, satisfies z_s>((z_t+1)/kappa)^(1/beta) and s-t>((1-beta)/beta^2)*log2(z_t+1)-log2(kappa)/beta^2. No occurrence theorem is asserted.

**Standing.** Author-recorded proof, tier 0. No independent review,
Lean warrant, whole-target proof or strictly weaker keystone is claimed.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/template_bounds|The complete proof gives the ordinary guards, bounds and control differences]].

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies finite completion and the bound K_t<=kappa on divergent ordinary sources]]. The local inverse and height inequalities are derived directly.

## How to verify

Read the linked proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/_index|the exact executable-evidence contract]].
The finite replay checks the specified ordinary histories and counterexamples.
The written argument carries the infinite quantifiers.

## Roadmap

The stated claim is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/_index|The source-descent sketch retains the fixed-original joint occurrence gap and the separate nonmerging alternative]].
