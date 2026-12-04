---
name: theory/models_computation/pair_trace/L9193_prefix_recharge_boundary
desc: "Finite recharge prefixes require an explicit terminal-fuel payment."
tags: []
sources: []
id: L9193
statement: |
  With S,x_i,A_i,c_i,L_i,w_i,tau as defined in the proof, put
  F_i=v_2((3-2^(a_i))x_i+1), R_i=F_(i+1)-F_i+a_i,
  O_N=sum_(i<N)w_(i+1)a_i and B_N=sum_(i<N)w_(i+1)R_i.
  For N<tau, w_N(A_N+F_N)-w_0F_0 <= B_N
  <= (9/2)O_N+(9/4)w_NF_N. There is no finite universal C
  with B_N<=C O_N on all such prefixes. With E_i from L9192 and
  G_N=log_2(3)sum_(i<N)w_(i+1)-w_N E_N, existence of G_N<=Phi_0-Phi_N+K with inf_N Phi_N> -infinity
  is equivalent, at L6000 scope and with absorption at 1, to the
  source having a bounded orbit.
status: proved
tier: 0
depends_on: [L9189, L9192, L6000]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:17:55Z
---

# theory/models_computation/pair_trace/L9193_prefix_recharge_boundary

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9193_prefix_recharge_boundary/_proof|_proof]]: Complete argument and scope for L9193.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_index|L9189]] supplies exact recharge and whole-run payment; [[theory/models_computation/pair_trace/L9192_centered_cofactor_balance/_index|L9192]] and [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]] supply the bounded correction on nonrepeating segments.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the exact guards, balances and finite witnesses]].
Run its documented `main.py` from the repository root. The mathematical
proof, not the finite run, supplies each infinite or continuous-parameter statement.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/history_accounts|history-account construction retains the simultaneous finite-cost and positive-surplus gap]].
L529 and the separate actual signed-excursion supplier remain open.
