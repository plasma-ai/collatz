---
name: theory/models_computation/pair_trace/L9192_centered_cofactor_balance
desc: "Real center-shift errors have a uniformly bounded weighted total; the odd-step cofactor creation remains explicit."
tags: []
sources: []
id: L9192
statement: |
  With the positive odd orbit, tau, a_i,F_i,w_i,R_i and B_y(N) of L9189,
  put rho_a=1/(2^a-3), E_i=log_2|x_i-rho_(a_i)|-F_i and
  delta_i=log_2|(x_(i+1)-rho_(a_(i+1)))/(x_(i+1)-rho_(a_i))|.
  For N<tau, R_i=log_2(3)+E_i-E_(i+1)+delta_i and
  B_y(N)=log_2(3)*sum_(i<N)w_(i+1)-w_N E_N+D_y(N), where
  D_y(N)=w_0 E_0-sum_(i<N)(w_i-w_(i+1))E_i+sum_(i<N)w_(i+1)delta_i.
  If the underlying ordinary segment is nonrepeating, then at L6000 scope
  |D_y(N)|<=y^(-2)[log_2(4y)+(2/3)C_log+3K/ln2], uniformly in N,
  where s=2^(-1/40), K=8/(1-s) and C_log=8[3/(1-s)+s/(1-s)^2].
  This bounds the center and Abel corrections, not the remaining bank.
status: proved
tier: 0
depends_on: [L6000, L9189]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:16:18Z
---

# theory/models_computation/pair_trace/L9192_centered_cofactor_balance

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9192_centered_cofactor_balance/_proof|_proof]]: Complete argument and scope for L9192.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L9189_recharge_occupation_comparison/_index|L9189 defines and proves the exact recharge account]].
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the nonrepeating reciprocal and counting bounds used for the corrections]].

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the full guards, exact identities and stated finite witnesses]].
Run its documented `main.py` from the repository root. Finite checks support
the algebraic interfaces; the proof supplies the infinite statements.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/_index|source-bank construction retains the unpaid cumulative cofactor term and the actual aggregate excursion alternative]].
No bound proving L529 is asserted.
