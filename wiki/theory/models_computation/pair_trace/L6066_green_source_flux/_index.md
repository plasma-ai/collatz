---
name: theory/models_computation/pair_trace/L6066_green_source_flux
desc: "The full integer Green function is finite; its signed source flux and first-exit bounds isolate escaping completion mass."
tags: []
sources: []
id: L6066
statement: |
  Let p>=3 be odd, T_p(x)=x/2 for even x and (p*x+1)/2 for odd x.
  For s>1 and 0<=a<s-1 put theta=s-a and
  G(x)=sum_{m>=1,t>=0:T_p^t(m)=x} A_t(m)^s*m^a,
  where A_t=p^(number of odd inputs)/2^t. Then G is finite at each
  positive integer, satisfies G=x^a+K_s G, and is the increasing limit
  of the Green functions restricted to paths in [1,B]. At nonperiodic
  x it satisfies G(x)<=x^s*zeta(theta), with normalized source tail
  at most M^(1-theta)/(theta-1) beyond m>M.
  Writing F(x)=G(x)/x^s, lambda(m)=m^(-theta),
  alpha(y)=[((p if y odd else 1)/2)*y/T_p(y)]^s and
  rho_t(m)=[A_t(m)*m/T_p^t(m)]^s, its signed flux through [1,B] tends
  to E=sum_m lambda(m)*lim_t rho_t(m). The first-exit upper bounds
  U_B=sum_{m>B}lambda(m)+sum_{m<=B,tau_B(m)<infinity}lambda(m)*rho_tau_B(m)
  decrease to E, where tau_B is the first exit from [1,B].
  At p=3, E=0 and G(x)=o(x^s) along nonperiodic positive integers
  are each equivalent to absence of divergent positive integer orbits.
  Neither equivalence excludes nontrivial positive cycles.
status: proved
tier: 0
depends_on: [L6000, L6001]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:11:19Z
---

# theory/models_computation/pair_trace/L6066_green_source_flux

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6066_green_source_flux/_proof|_proof]]: Proof of finiteness, critical source tails, signed flux and the first-exit approximation.

[[theory/models_computation/pair_trace/L6066_green_source_flux/duality|duality]]: Fixed completion measures and strict sub-power supersolutions, with their multiplier-specific hypotheses.

[[theory/models_computation/pair_trace/L6066_green_source_flux/evidence/_index|evidence/]]: Exact executable checks and scope for L6066.

[[theory/models_computation/pair_trace/L6066_green_source_flux/limits|limits]]: Actual return counterexamples and the exact full-conductor integer-entry correction.

***

The construction retains every positive integer source and all incoming
lengths, odd counts and intermediate heights. Its proved critical growth
bound does not supply the subcritical growth needed to exclude divergence.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the carry on nonrepeating integer prefixes]], and
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 gives finite completion on divergent three-map orbits]].
These are used only in the p=3 converse and exit-mass comparisons.

## Verification

Author-recorded, tier 0. The argument is in [_proof.md](_proof.md);
[limits.md](limits.md) gives exact failures of return-loss shortcuts and
the signed integer-entry correction. [duality.md](duality.md) records
the fixed-measure and strict supersolution interfaces with their scope.
From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6066_green_source_flux/evidence/main.py`.
Exact finite checks do not prove the asymptotic conclusions; the proof does.

## Roadmap

The stated construction and identities are proved at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/green_boundary|The Green boundary sketch]] keeps the missing same-source signed estimate and separate cycle obligation explicit.
