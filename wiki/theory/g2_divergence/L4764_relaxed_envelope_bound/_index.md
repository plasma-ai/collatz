---
name: theory/g2_divergence/L4764_relaxed_envelope_bound
title: "Relaxed global growth bound for the moving-centre envelope"
desc: "The proposed 7/10 binary-logarithm upper bound would exclude infinite positive P5 histories; its arbitrary-switch arithmetic input remains open."
tags: []
sources: []
id: L4764
statement: |
  For the envelope H_(3/5) of L4762, there exist real C and z_0>=4
  such that every ordinary integer z>=z_0 with v_2(z) in {2,3} satisfies
  H_(3/5)(z)<=(7/10)*log_2(z)+C.
status: open
depends_on: ["L4762"]
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T19:19:58Z
---

# Relaxed global growth bound for the moving-centre envelope

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. Finite tests and a whole two-run subfamily
do not prove the stated uniform bound. Its strength relative to L528 is
unknown; no strictly weaker keystone assertion is made.

**Dependency role.** [[theory/g2_divergence/L4762_moving_centre_envelope/_index|L4762 defines and evaluates the finite envelope used here]].

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/envelope_growth|conditional consumer]] proves that this bound
would exclude infinite positive P5 histories. It does not supply unrestricted
H2 coverage. [[theory/g2_divergence/L4765_two_run_envelope_bound/_index|L4765 proves the bound with zero additive constant on the complete two-run test family]].

[[theory/g2_divergence/L4766_fixed_run_bank_height/_index|L4766 proves HG on every fixed class of attaining run counts]],
with a constant depending on that count. The
[[theory/g2_divergence/L4769_uniform_run_cost/_index|open uniform run-cost bound]]
would make the consumer independent of the number of runs. Neither
fixed-class constants nor finite least-source tests establish this statement.
The missing input is an ordinary-source height saving through arbitrary
switching; its exact charged form and first tests are on that research page.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence/_index|evidence]] reconstructs the declared finite
inputs with integer comparisons. No finite test is an asymptotic premise.
