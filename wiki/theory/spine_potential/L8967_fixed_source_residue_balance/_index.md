---
name: theory/spine_potential/L8967_fixed_source_residue_balance
desc: "Exact residue-balance and delayed-birth identities characterize the full fixed-source Green norm without proving contraction."
tags: []
sources: []
id: L8967
statement: |
  For the fixed v of L8963 let M_H=sum_m v(m)sum_(0<=t<H)lambda_t(m)^s,
  K_H(y)=sum_(m,t<H:T^t(m)=y)v(m)lambda_t(m)^s, s=1/4.
  For k,H>=1, sum_y K_H(y)lambda_k(y)^s=M_(H+k)-M_k.
  Finite M=lim_H M_H is equivalent to existence of a fixed k>=1
  with limsup_H (M_(H+k)-M_k)/M_H<1. For infinite M the identity
  gives liminf of this ratio at least one, not necessarily convergence.
  Let L_H=sum_m v(m)sum_(h(m)<=t<H)lambda_t(m)^s and
  N_H(k)=sum_m v(m)sum_(h(m)<=t<H)lambda_(t+k)(m)^s.
  Then L_(H+k)=D_k(H)+N_H(k), where
  D_k(H)=sum_m v(m)sum_(h(m)<=t<min(h(m)+k,H+k))lambda_t(m)^s,
  empty when h(m)>=H+k. D_k(H) increases to finite positive D_k.
  Existence of k>=1, 0<=rho<1 and finite C with N_H(k)<=rho L_H+C
  for every H is equivalent to finite M.
status: proved
tier: 0
depends_on: [L8963, L8964]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T16:50:37Z
---

# theory/spine_potential/L8967_fixed_source_residue_balance

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8967_fixed_source_residue_balance/_proof|_proof]]: Exact residue-balance and delayed-birth identities characterize the full fixed-source Green norm without proving contraction. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination,
formal verification, or solution of L529 is asserted.

**Dependency roles.** [[theory/spine_potential/L8963_transported_seed_moment/_index|L8963 pays birth mass]] and [[theory/spine_potential/L8964_transported_two_window_identity/_index|L8964 pays the early segment]]. The identities follow from the cocycle.

The [complete argument](_proof.md) gives the hypotheses, boundaries and
scope. The [[research/spine_potential/late_source_green/transported_seed/evidence/_index|shared executable evidence]]
retains exact inputs, coefficient certificates and selected finite controls.
The finite checks do not replace the universal analytic arguments.

## Roadmap

The stated result is proved at author scope.
The [[research/spine_potential/late_source_green/transported_seed/_index|transported-source sketch]]
keeps the remaining all-horizon source-price estimate explicit.
