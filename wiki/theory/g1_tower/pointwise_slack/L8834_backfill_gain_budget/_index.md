---
name: theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget
desc: |
  All backfill joins of an arbitrary positive subtotal tree have an o(n) gain budget.
tags: []
sources: []
id: L8834
statement: |
  Let a path have positive integer banks m_i and tolls C_i prime to six,
  integer D_i,K_i>=2 and 2^K_i m_(i+1)=3^D_i m_i+C_i, with fixed m_0=M.
  For a prefix of n>=1 edges
  let B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i, X=2^B_n m_n,
  x_0=3^E_n M, and x_(i+1)=2^B_i 3^(E_n-E_(i+1))C_i. For any rooted
  tree partitioning these leaves, let g_v be the gcd of a node's r_v child
  subtotals, H_v their sum divided by g_v, and
  Psi_v=log2 sm(H_v)-sum_children log2 out(sigma_u/g_v), where out removes
  the factors 2 and 3 and sm(z)=z/out(z). A backfill node is a node on
  the source chain whose source child contains the node's largest-index leaf.
  For every delta>=0, sum_backfill max(Psi_v-delta log2 H_v,0)
  <=log2(X/x_0). If log2 C_i<=951K_i/1000, the latter is at most
  sum_(i<n)-log2(1-2^(-49K_i/1000)), which is o(n) along any one
  infinite path with K_i tending to infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_proof|_proof]]: Complete author-recorded argument for L8834.

***

## Statement and standing

The statement allows arbitrary arity and nonconsecutive leaf subsets.
The bound retains the full gcd at each join; no coprimality of internal
banks is assumed. The [_proof.md](_proof.md) gives the exact source-join
identity and its telescoping consequence. Standing is proved, tier 0,
author-recorded; no independent review or Lean proof is claimed.

This bound removes backfills from the linear-gain part of a tree attack.
It leaves record joins, where a new largest-index toll is introduced,
uncontrolled. [[research/spine_potential/pointwise_slack/trees|The tree
accounting]] explains why the remaining divisor payments matter.

## How to verify

Read the algebraic proof. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|evidence entry point]]
checks exact rational instances at arities two through eight, including
positive-five controls. Those finite checks do not replace the proof.

## Roadmap

The stated backfill bound has no open mathematical obligation. A uniform
bound at record joins remains outside its conclusion.
