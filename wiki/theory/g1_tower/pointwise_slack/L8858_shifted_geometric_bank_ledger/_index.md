---
name: theory/g1_tower/pointwise_slack/L8858_shifted_geometric_bank_ledger
desc: |
  Geometric cuts of the shifted cumulative clock retain every boundary bank at a fixed fractional total price.
tags: []
sources: []
id: L8858
statement: |
  Let 2^K_i m_(i+1)=3^D_i m_i+C_i be an infinite path of positive
  integer banks and tolls prime to six, with integer D_i,K_i>=2, m_0=M,
  B_j=sum_(i<j)K_i and log2 m_j-log2 M<=theta B_j+c, where
  c>=0 and theta=log2(3)-1. Choose b>=2 with theta*b>=max(1,log2 M+c)
  and R>=2. Define t_0=0 and t_(k+1) as the least j>t_k with
  B_j+b>=R(B_(t_k)+b). These indices exist. At n=t_q and N=B_n,
  each block span s_k satisfies s_k>=(R-1)max(1,log2 m_(t_k))/theta,
  and the complete interior-bank charge L=sum_(1<=k<q)log2 m_(t_k)
  is at most theta(N+b)/(R-1), with q<=log_R((N+b)/b).
  For Lambda=N-log2 M-sum_(i<n)log2 C_i, X=2^N m_n, and the
  analogous block quantities, Lambda=sum_k Lambda_k+L and
  sum_k log2 X_k=log2 X+L. Thus a block inequality with terminal
  slack delta>=0 charges precisely (1+delta)L when summed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T13:12:21Z
---

# theory/g1_tower/pointwise_slack/L8858_shifted_geometric_bank_ledger

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8858_shifted_geometric_bank_ledger/_proof|_proof]]: Geometric cuts of the shifted cumulative clock retain every boundary bank at a fixed fractional total price.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.



**How to verify.** Read the [complete argument](_proof.md) and the
[[theory/g1_tower/pointwise_slack/evidence/_index|shared exact evidence and its finite coverage]].
The [[research/spine_potential/pointwise_slack/spans|small-source analysis]] explains the role of this
statement and the remaining arithmetic gap.

## Roadmap

The stated argument has no open step at author standing. The generalized
infinite-path exclusion remains open.
