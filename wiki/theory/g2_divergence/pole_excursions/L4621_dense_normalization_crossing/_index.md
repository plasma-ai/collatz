---
name: theory/g2_divergence/pole_excursions/L4621_dense_normalization_crossing
title: "Two exact crossing families for dense-pole normalization"
desc: "Two exact crossing families for dense-pole normalization."
tags: []
sources: []
id: "L4621"
statement: "In the canonical 49/64 normalization of L4620, every r>=7 has its first positive shadow at time H+7, remaining exponent j, and ternary-unit numerator p=((49*2^H-3c)*3^j+1)/2^(H+1), where (c,delta)=(73,6) for odd r and (121,7) for even r, j=r-delta is positive odd, and H=v2(c*3^(j+1)-1)>=3. The shadow is p/(49*3^j) in (0,1/2), and exactly delta input odd steps have elapsed. The six cases r=1..6 clear without a positive crossing. The remaining positive phase is exactly p'=(p+49*e*3^(j-e))/2, j'=j-e, e=p mod 2; if G(j,p) is its clearing time and p_f its terminal numerator, the full canonical return gap is g_r=H+7+G(j,p)+C(-p_f), where C is the specified integral-carry closing length. The full binomial equality fixes p, not merely p*2^(H+7)=64 mod 3^j."
status: "proved"
tier: 0
depends_on: ["L4620"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# Two exact crossing families for dense-pole normalization

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4621_dense_normalization_crossing/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** In the canonical 49/64 normalization of L4620, every r>=7 has its first positive shadow at time H+7, remaining exponent j, and ternary-unit numerator p=((49*2^H-3c)*3^j+1)/2^(H+1), where (c,delta)=(73,6) for odd r and (121,7) for even r, j=r-delta is positive odd, and H=v2(c*3^(j+1)-1)>=3. The shadow is p/(49*3^j) in (0,1/2), and exactly delta input odd steps have elapsed. The six cases r=1..6 clear without a positive crossing. The remaining positive phase is exactly p'=(p+49*e*3^(j-e))/2, j'=j-e, e=p mod 2; if G(j,p) is its clearing time and p_f its terminal numerator, the full canonical return gap is g_r=H+7+G(j,p)+C(-p_f), where C is the specified integral-carry closing length. The full binomial equality fixes p, not merely p*2^(H+7)=64 mod 3^j.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_index|L4620]] defines the canonical normalization and the exact closing policy; this proof derives its first positive crossing and remaining recurrence without a speed assumption.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
