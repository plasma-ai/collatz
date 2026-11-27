---
name: theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns
title: "Finite dense-pole returns and a complete periodic depth control"
desc: "Finite dense-pole returns and a complete periodic depth control."
tags: []
sources: []
id: "L4620"
statement: "For phi(x)=(49x+1)/64 and every integer B, there exist finite equal-length, equal-weight words u,v whose affine identity T_v((49x+B)/64)=phi(T_u(x)) has arbitrarily large positive ordinary realizers on its literal cylinder; no occurrence on an arbitrary fixed pair is asserted. The retained 12-step residue cover has 4096 rows, odd count at most 7 and absolute carry constant at most 4115941; its invariant core [-2157,2157] has 4315 specified returns of length at most 74. Consequently, for every r>=1, the input/output burst (11110)^r/1^(5r), followed by output-zero normalization until its slope exponent is zero and then this specified carry policy, gives a finite closed pair U_r,V_r. Every finite concatenation has positive ordinary original realizers n=47 mod 64 and m=(49n+1)/64<n. For any infinite concatenation with r>=60, the formal input full depth is 12 at each block boundary, without a speed assumption. The r=256 closed pair has length 1803, weight 1287, every input and output prefix multiplier at least one, and periodic full depths D_input(0)=12, min D_output=1695 and max D_output=3858. Its common period multiplier exceeds one and both reciprocal-multiplier sums converge. Its infinite literal sources are negative rationals, so no infinite positive ordinary realization is asserted."
status: "proved"
tier: 0
depends_on: ["L3924", "L8390"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-31T21:28:12Z
---

# Finite dense-pole returns and a complete periodic depth control

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_proof|_proof]]: Exact argument, original guards, controls and scope.

***

**Statement.** For phi(x)=(49x+1)/64 and every integer B, there exist finite equal-length, equal-weight words u,v whose affine identity T_v((49x+B)/64)=phi(T_u(x)) has arbitrarily large positive ordinary realizers on its literal cylinder; no occurrence on an arbitrary fixed pair is asserted. The retained 12-step residue cover has 4096 rows, odd count at most 7 and absolute carry constant at most 4115941; its invariant core [-2157,2157] has 4315 specified returns of length at most 74. Consequently, for every r>=1, the input/output burst (11110)^r/1^(5r), followed by output-zero normalization until its slope exponent is zero and then this specified carry policy, gives a finite closed pair U_r,V_r. Every finite concatenation has positive ordinary original realizers n=47 mod 64 and m=(49n+1)/64<n. For any infinite concatenation with r>=60, the formal input full depth is 12 at each block boundary, without a speed assumption. The r=256 closed pair has length 1803, weight 1287, every input and output prefix multiplier at least one, and periodic full depths D_input(0)=12, min D_output=1695 and max D_output=3858. Its common period multiplier exceeds one and both reciprocal-multiplier sums converge. Its infinite literal sources are negative rationals, so no infinite positive ordinary realization is asserted.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924]] (finite completion with kappa(n)>=n+1) and [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390]] (P_n>=1 at a least-completion divergent H2 source) are used only for the conditional minimum-completion source price. The all-parameter finite closure has its own complete exact residue/core certificate; its evidence is author verification, not independent-tier verification.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The stated result is complete at author standing. It supplies no actual cofinal entrance or bounded-depth exit theorem for a divergent ordinary source.

## How to verify

Read the [argument](_proof.md) and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.
