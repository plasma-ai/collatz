---
name: theory/g2_divergence/pole_excursions/L8397_periodic_zero_shadow_optimum
title: "Every periodic zero-shadow prefix has its exact unrestricted inverse optimum"
desc: "Every periodic zero-shadow prefix has its exact unrestricted inverse optimum."
tags: []
sources: []
id: "L8397"
statement: "Let W_t be the length-t prefix of 110110..., A_t its number of ones, P_t=3^A_t/2^t and w_t=F_W_t(0), for t>=0. Among all finite inverse words at w_t that stay in the dyadic rationals, using E(x)=2x with weight 1/2 and O(x)=(2x-1)/3 with weight 3/2 whenever its factor of three cancels, the maximum product of weights is exactly P_t. Reversing W_t to zero attains it. There is no length or odd/even quota. This is a formal shadow statement, not an ordinary orbit of zero."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:20:00Z"
updated: 2026-12-04T04:16:31Z
---

# Every periodic zero-shadow prefix has its exact unrestricted inverse optimum

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** Let W_t be the length-t prefix of 110110..., A_t its number of ones, P_t=3^A_t/2^t and w_t=F_W_t(0), for t>=0. Among all finite inverse words at w_t that stay in the dyadic rationals, using E(x)=2x with weight 1/2 and O(x)=(2x-1)/3 with weight 3/2 whenever its factor of three cancels, the maximum product of weights is exactly P_t. Reversing W_t to zero attains it. There is no length or odd/even quota. This is a formal shadow statement, not an ordinary orbit of zero.

**Standing.** Author-recorded proof, tier 0. No independent review, Lean
warrant, or proof of L528 is claimed. The finite and formal scopes in the
statement are essential.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/shadow_quota|The complete proof is in the section “A native signed-basin bound” and its following deductions]]. A native basin-of-five inequality controls all inverses before binary clearing. After clearing, positivity reduces any improving ordinary ancestor to 1,2,3,4, whose entire forward orbits close the proof.

**Dependency roles.** No external theorem is used; the native signed-basin estimate is proved in the argument.

## How to verify

Read the complete argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/_index|the exact evidence contract]]. The owned main.py reruns the declared arithmetic and finite
certificates. The written reductions carry all-length and all-parameter
quantifiers; successful finite examples alone do not supply those reductions.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|The source-descent sketch retains the missing actual-source occurrence link]].

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/mixed_start_rays|A research page reports the same optimum for the start 93 in place of 0, with 93 the least donor of every history into a value of that ray]].
A second reader judged that the report stands. It is a report and has no tier.
