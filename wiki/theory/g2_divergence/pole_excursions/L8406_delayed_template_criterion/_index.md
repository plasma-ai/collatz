---
name: theory/g2_divergence/pole_excursions/L8406_delayed_template_criterion
title: "Exact delayed-template selection and cofinal recurrence"
desc: "A two-time valuation-gain criterion for strict actual inverse templates and an exact characterization of their cofinal representation."
tags: []
sources: []
id: "L8406"
statement: "For a fixed positive shortcut 3x+1 source n, write z_t=T^t(n), let A_t count the odd inputs before t, and put P_t=3^A_t/2^t. Fix t<u with P_t>=1 and z_u!=z_t, put r=v3(z_u-z_t), and let j_a(u) be the position of the a-th most recent odd input before u. With empty maximum zero, G_t(u)=max_{1<=a<=min(r,A_u),j_a(u)>t} 3^a/2^(u-j_a(u)). There is an s with t<s<u for which V=W[s,u) has a positive integral inverse at z_t and P_V>P_t if and only if G_t(u)>P_t. Every such inverse is m=z_s+(z_t-z_u)*2^(u-s)/3^(A_u-A_s). For a divergent source define kappa(n)=lim_t (z_t+1)/P_t. If n diverges, strict delayed templates exist at cofinally many target cuts if and only if some positive strict merging ancestor m, meaning a common future and kappa(m)<kappa(n), is an accumulation point of the actual orbit in the 2-adic topology. This does not assert that any such event or accumulation point exists."
status: "proved"
tier: 0
depends_on: ["L3924", "L8390", "L8405"]
created: 2026-10-28T05:20:00Z
updated: 2026-10-31T21:28:12Z
---

# Exact delayed-template selection and cofinal recurrence

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** For a fixed positive shortcut 3x+1 source n, write z_t=T^t(n), let A_t count the odd inputs before t, and put P_t=3^A_t/2^t. Fix t<u with P_t>=1 and z_u!=z_t, put r=v3(z_u-z_t), and let j_a(u) be the position of the a-th most recent odd input before u. With empty maximum zero, G_t(u)=max_{1<=a<=min(r,A_u),j_a(u)>t} 3^a/2^(u-j_a(u)). There is an s with t<s<u for which V=W[s,u) has a positive integral inverse at z_t and P_V>P_t if and only if G_t(u)>P_t. Every such inverse is m=z_s+(z_t-z_u)*2^(u-s)/3^(A_u-A_s). For a divergent source define kappa(n)=lim_t (z_t+1)/P_t. If n diverges, strict delayed templates exist at cofinally many target cuts if and only if some positive strict merging ancestor m, meaning a common future and kappa(m)<kappa(n), is an accumulation point of the actual orbit in the 2-adic topology. This does not assert that any such event or accumulation point exists.

**Standing.** Author-recorded proof, tier 0. No independent review,
Lean warrant, whole-target proof or strictly weaker keystone is claimed.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/selector_and_recurrence|The complete proof gives the ordinary guards, bounds and control differences]].

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies finite completion, the bound K_t<=kappa(n), and hence a finite set of candidate originals]]. [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 supplies the full merging multiplier comparison and the common actual future]]. [[theory/g2_divergence/pole_excursions/L8405_template_height_bounds/_index|L8405's proof supplies the ordinary inverse-word induction and the common-parity-prefix lemma]].

## How to verify

Read the linked proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/_index|the exact executable-evidence contract]].
The finite replay checks the specified ordinary histories and counterexamples.
The written argument carries the infinite quantifiers.

## Roadmap

The stated claim is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/_index|The source-descent sketch retains the fixed-original joint occurrence gap and the separate nonmerging alternative]].
