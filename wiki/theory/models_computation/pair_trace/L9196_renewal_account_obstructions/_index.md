---
name: theory/models_computation/pair_trace/L9196_renewal_account_obstructions
desc: "Integrable full-run accounts and their fixed positive horizon mixtures fail strict surplus."
tags: []
sources: []
id: L9196
statement: |
  For P_a and P as defined in the proof, set A=P_1,
  B=sum_(a>=2)P_a, R_A=sum_(j>=0)A^j, K=R_A1, Q=R_AB,
  and V_m=sum_(j=0)^m Q^jK. Every V_m has finite inverse-square
  cost and (I-P)V_m=1-BQ^mK. For every beta_m>=0 with
  0<sum beta_m<infinity, if V_beta=sum beta_m V_m has finite cost,
  V_beta-PV_beta is negative at some positive odd endpoint.
  This remains true with any strictly positive nonincreasing birth
  reward replacing 1. The exact pointwise finite account Gamma for
  forward words (1) and (2,1) has negative surplus for their complete
  induced operator, already at endpoint 91. No fixed number of its
  descending blocks forces contraction on every positive source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:17:55Z
---

# theory/models_computation/pair_trace/L9196_renewal_account_obstructions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9196_renewal_account_obstructions/_proof|_proof]]: Complete argument and scope for L9196.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** The failure statements are proved directly from exact positive-integer guards. [[theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_index|L9195]] is their intended consumer, not a premise of the counterexamples.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the exact guards, balances and finite witnesses]].
Run its documented `main.py` from the repository root. The mathematical
proof, not the finite run, supplies each infinite or continuous-parameter statement.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/history_accounts|history-account construction retains the simultaneous finite-cost and positive-surplus gap]].
L529 and the separate actual signed-excursion supplier remain open.
