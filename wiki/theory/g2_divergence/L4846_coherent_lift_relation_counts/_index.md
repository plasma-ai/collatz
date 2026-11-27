---
name: theory/g2_divergence/L4846_coherent_lift_relation_counts
title: "Coherent lift comparison and source-specific relations"
desc: "An exact extra torus coordinate separates the original source from its finite lifts; nonnegative relation counts describe the signed correction without giving a resolvent sign."
tags: []
sources: []
id: L4846
statement: |
  Fix one positive shortcut ternary orbit x_t=T^t(n), N>=1 and
  b_t=2^(N-t)3^(o_t) for0<=t<=N. Put
  F_N^sharp(s,u,v)=sum_(t<N)s^t u^(x_t)v^(b_t).
  Specializing v=u^m gives the exact N-prefix of n+2^N m for every
  nonnegative integer m, while v=1 gives F_N. Let
  A_k=integral_(T^2)|F_N|^(2k), B_k=integral_(T^3)|F_N^sharp|^(2k).
  Then rho_k=A_k-B_k is the nonnegative integer count of ordered
  k-tuple pairs with equal time and spatial sums but unequal b sums.
  In particular B_1=N, B_2=2N^2-N, rho_1=0 and rho_2=4P_N.
  For a fixed original source, rho_k(N) is nondecreasing in N, and
  rho_(k+1)(N)>=N rho_k(N). For lambda>0 the comparison
  L_(N,lambda)=integral_(T^3)lambda|F_N^sharp|^2/(1+lambda|F_N^sharp|^2)
  lies between N/(lambda^(-1)+2N-1) and N/(lambda^(-1)+N).
  If lambda N^2<1, then W_lambda(|F_N|^2)-L_(N,lambda)
  equals sum_(k>=1)(-1)^(k+1)lambda^k rho_k, absolutely convergently.
  The original minus comparison remains an explicit signed correction;
  no favorable resolvent sign or permanent payment follows from these facts.
status: proved
tier: 0
depends_on: [L4823]
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:59:03Z
---

# Coherent lift comparison and source-specific relations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4846_coherent_lift_relation_counts/_proof|_proof]]: Author proof of L4846 with its exact quantifiers and limitations.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or
formal verification. The finite evidence supports only the stated clauses.

[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823 supplies the exact affine lifts and the original fourth-moment identity used for rho_2]].
The comparison does not replace one integer source by independent orbit
phases: its difference from the original integral is retained exactly.
[[theory/g2_divergence/L4847_signed_coherent_lift_comparison/_index|L4847 shows that the correction can have the wrong local sign even at a useful scale]].

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/_index|The source-correction construction explains the remaining permanent signed payment]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/_index|The finite evidence replays the exact witnesses and declared error bounds]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The original-source
permanent signed estimate and L528 remain open.
