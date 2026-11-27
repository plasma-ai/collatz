---
name: theory/g2_divergence/L9433_ternary_refinement_character_law
title: "Ternary refinement character law"
desc: "Exact two-refinement correlations, a product digit law and an eight-over-twenty-seven bound for three successive digit annihilators."
tags: []
sources: []
id: L9433
statement: |
  Fix M>=0 and theta in [0,1) away from clock boundaries. Put
  rho=log_3(2), a_s=ceil(s rho-theta), and n_s=3^a_s 2^(M-s).
  For nonzero lambda in F_2^(M+1), let F_lambda(y) be
  (-1)^(sum lambda_s floor(n_s y)), with y uniform on [0,2).
  Both F_lambda(y) and F_lambda(3y) have mean zero, and their product
  has mean (-1)^e/3^g, where g is the number of occupied a-levels and
  e the number occupied by two selected rows. Their simultaneous +1
  event has measure at most 1/3. Define the digit vector by
  delta_s=(floor(3n_s y)-3floor(n_s y)) mod 2. It has independent
  a-level groups: singleton probabilities (2/3,1/3), and double groups
  uniform on 00,01,10. Every affine codimension-r subspace has mass at
  most (2/3)^r. With G_lambda(y)=F_lambda(y)F_lambda(3y), the event
  G_lambda(y)=G_lambda(3y)=G_lambda(9y)=+1 has measure at most 8/27.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Ternary refinement character law

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9433_ternary_refinement_character_law/_proof|_proof]]: Exact two-refinement correlations, a product digit law and an eight-over-twenty-seven bound for three successive digit annihilators.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
keystone classification or proof of L528 is claimed.

Fix M>=0 and theta in [0,1) away from clock boundaries. Put
rho=log_3(2), a_s=ceil(s rho-theta), and n_s=3^a_s 2^(M-s).
For nonzero lambda in F_2^(M+1), let F_lambda(y) be
(-1)^(sum lambda_s floor(n_s y)), with y uniform on [0,2).
Both F_lambda(y) and F_lambda(3y) have mean zero, and their product
has mean (-1)^e/3^g, where g is the number of occupied a-levels and
e the number occupied by two selected rows. Their simultaneous +1
event has measure at most 1/3. Define the digit vector by
delta_s=(floor(3n_s y)-3floor(n_s y)) mod 2. It has independent
a-level groups: singleton probabilities (2/3,1/3), and double groups
uniform on 00,01,10. Every affine codimension-r subspace has mass at
most (2/3)^r. With G_lambda(y)=F_lambda(y)F_lambda(3y), the event
G_lambda(y)=G_lambda(3y)=G_lambda(9y)=+1 has measure at most 8/27.



The [proof](_proof.md) gives the complete argument at this scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/_index|finite evidence owner]] states
its exact inputs, command and limits. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py`.
Finite checks do not replace the written all-order deductions.

## Roadmap

The period law is complete at author standing. [[theory/g2_divergence/L9434_quantitative_pd_refinement_banks/_index|L9434 pays for conversion to actual-pd banks]]. Uniform short-interval estimates remain open.
