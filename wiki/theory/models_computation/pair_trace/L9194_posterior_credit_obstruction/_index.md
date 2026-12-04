---
name: theory/models_computation/pair_trace/L9194_posterior_credit_obstruction
desc: "Vanishing full-cylinder uncertainty cannot pay the next original-source recharge."
tags: []
sources: []
id: L9194
statement: |
  For the original weights y^(-2), no universal finite C pays every
  next recharge w_(k+1)R_k by C y^(-2)U or by C y^(-2)H,
  where U is the relative non-source mass in the complete guarded
  source cylinder and H is its conditional Shannon entropy.
  For every k>=2 there is a convergent positive source with a k-step prefix ending
  at 11, U<121/(2*9^k), H tending to zero, and
  y^2 w_(k+1)R_k>675/289. Retaining past information at the price
  B_N<=y^(-2)[F_0+(9/2)(-log_2 pi(C_N))], with the normalized
  inverse-square odd prior pi, also fails at y=27,N=40.
status: proved
tier: 0
depends_on: [L9189]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:17:55Z
---

# theory/models_computation/pair_trace/L9194_posterior_credit_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9194_posterior_credit_obstruction/_proof|_proof]]: Complete argument and scope for L9194.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_index|L9189]] supplies the recharge definitions and the original-source pricing convention.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the exact guards, balances and finite witnesses]].
Run its documented `main.py` from the repository root. The mathematical
proof, not the finite run, supplies each infinite or continuous-parameter statement.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/history_accounts|history-account construction retains the simultaneous finite-cost and positive-surplus gap]].
L529 and the separate actual signed-excursion supplier remain open.
