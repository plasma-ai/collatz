---
name: theory/g2_divergence/L4375_inhomogeneous_phase_inverse_cost
title: "Integral cost of an inhomogeneous phase inverse"
desc: "A finite two-jump inverse gives primitive long zero rows and a unit or ternary first failure, but its integer denominator makes complete primitive surplus tend to minus infinity."
tags: []
sources: []
id: L4375
statement: |
  Let 1<R<4/3, rho=log_3(2), b_0=log_3(2/R), and N be a positive
  lower record of frac(N rho): 0<frac(N rho)<frac(s rho) for 0<s<N.
  Put n=N-1, K_j=floor(b_0+j rho), x_j=(2/R)2^j/3^K_j,
  L=3^(N-K_n), gamma_j=(-1)^j 3^(n-K_n-j+K_j),
  e_0=floor(N rho)-K_n in {0,1}, t=(L-(-1)^N 3^e_0)/2 and mu=-t.
  Then gamma is integral and primitive; for the rows of L4368,
  sum_(j<N) gamma_j N_s(x_j)+mu vanishes for 0<=s<N and equals
  J=-(-1)^N 3^e_0 in {1,-1,3,-3} at s=N. Its coefficient l1 norm is
  Theta_R(L), with log_2 L=(log_2(3)-1)N+O_R(1).
  On clean actual reverse-consecutive banks realizing a sufficiently small
  positive common phase perturbation, the initial source is
  S=alpha'_T (L/5)(1-(-2/3)^N). The full first-failure odd content is
  |J|, the dyadic content is one, and kappa=1. Its surplus satisfies
  sigma<=-(log_2(3)-1)N+O_(orbit,R)(1), hence tends to minus infinity.
  Unbounded original-pd depths and finite deposits supply such banks for
  each fixed N, without a bound on T(N). No bounded-depth coverage or
  universal lower bound on all inhomogeneous completions is asserted.
status: proved
standing: stale
tier: 0
depends_on: ["L4360", "L4367", "L4368"]
created: 2026-10-27T00:02:51Z
updated: 2026-10-31T20:26:15Z
---

# Integral cost of an inhomogeneous phase inverse

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4375_inhomogeneous_phase_inverse_cost/_proof|_proof]]: A finite two-jump inverse gives primitive long zero rows and a unit or ternary first failure, but its integer denominator makes complete primitive surplus tend to minus infinity.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This result does not settle L528.
It is stale because it rests on L4360 and L4367, which are stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope. Its dependencies are
[[theory/g2_divergence/L4360_first_failed_shift_primitive_content/_index|L4360]], [[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367]], [[theory/g2_divergence/L4368_full_phase_integral_lattice/_index|L4368]]; their mathematical roles are stated in the proof.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_budget|The source and height analysis places the result in the whole-target sketch]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page gives the finite domains and limitations]].
The infinite conclusions rest on the written arguments, not the finite tests.

## Roadmap

The stated proposition is proved at author standing. Selected full primitive
height on an actual H2 history remains open.

Lifting the stale mark needs an independent re-verification of the whole
card, once L4360 and L4367 are re-verified.
