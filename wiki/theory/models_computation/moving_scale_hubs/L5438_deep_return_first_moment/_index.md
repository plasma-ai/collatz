---
name: theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment
title: "A complete-return first moment supplies the hub consumer"
desc: "Short high paths are bounded, leaving a scalar first-dip count with complete future labels and an exact signed occupation balance."
id: "L5438"
statement: "Use the selected support and W of L5429, H=2A and K=32 log_2 A+7. For 2<=R<=A/4 define ordinary first-dip masses p_u with pre-dip odd clock <=K, L=sum p_u f_H(u), and P=sum u p_u as in the proof. If R>=4K and N is the number of exiting sources, W<=6N(2K+1)(1+2AK/R)/R+L(L-1)+4NL/R. If fertile odd w<R reaches H and X=(A/2-1)/2^52>=64w, then L>=(2^(-46)/18660)(X/w)^(21/32). For A>=64, at R(A)=2^ceil(5 log_2 A/8), let Gamma=HL/P, with Gamma=0 when P=0. Then liminf Gamma/A^(1/32)=0 implies boundedness, and eventual Gamma=O(A^(1/64)) gives L=O(A^(41/64)), W=O(A^(41/32)), and M(m)=O(m^42). The actual stopped occupation satisfies HL<=P+Delta/2, Delta=sum_odd(n+1)mu(n)-sum_even n mu(n)."
status: "proved"
tier: 0
depends_on: ["L5429", "L5433", "L5436"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# A complete-return first moment supplies the hub consumer

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_proof|_proof]]: Short high paths are bounded, leaving a scalar first-dip count with complete future labels and an exact signed occupation balance.

***

The [[theory/models_computation/moving_scale_hubs/L5436_finite_arm_integer_spacing/_index|integer-spacing theorem]]
supplies the part of the [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|actual fork population]]
that stays above a growing cutoff. The
[[theory/models_computation/moving_scale_hubs/L5433_single_height_selected_code/_index|single-height support floor]]
also gives a direct lower consumer for the remaining first moment.

All implications are conditional. In particular no upper bound for
\(\Gamma\) or for the signed defect is obtained. The
[[theory/models_computation/moving_scale_hubs/L5439_complete_return_defect_bound/_index|complete-return defect estimate]]
records the missing input separately. The future after the first dip has
no time cutoff.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_proof|_proof.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The argument is author-recorded at tier 0; no independent verification is claimed.
