---
name: theory/models_computation/pair_trace/L9197_source_power_account_obstruction
desc: "Every source-power waiting account with the displayed finite-cost bound has negative surplus."
tags: []
sources: []
id: L9197
statement: |
  For real p,s>=0 with s-p<1, let r_p(y)=y^(-p),
  q_s(y)=y^s/(1+y^s), and
  V_(p,s)(x)=sum_(y odd,n>=0:S^n y=x)c_n(y)^2 r_p(y)q_s(y)^n.
  Then sum_(x odd)V_(p,s)(x)/x^2
  <=sum_(y odd)[y^(-p-2)+y^(s-p-2)]<infinity.
  Nevertheless V_(p,s)-P V_(p,s) is negative somewhere for every
  such p,s. The actual path 255->4373 with word 1^7 suffices for
  0<=s<=1; source 27 at odd time 26, endpoint 1079, suffices
  for s>=1. This excludes only the displayed source-power family.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:17:55Z
---

# theory/models_computation/pair_trace/L9197_source_power_account_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9197_source_power_account_obstruction/_proof|_proof]]: Complete argument and scope for L9197.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** The cost and failure are direct exact calculations. The account is tested as a supplier to [[theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_index|L9195]], whose target equivalence is not a no-go theorem.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the exact guards, balances and finite witnesses]].
Run its documented `main.py` from the repository root. The mathematical
proof, not the finite run, supplies each infinite or continuous-parameter statement.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/history_accounts|history-account construction retains the simultaneous finite-cost and positive-surplus gap]].
L529 and the separate actual signed-excursion supplier remain open.
