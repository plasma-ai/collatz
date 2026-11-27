---
name: theory/g2_divergence/L13000_paid_original_height_bounds
title: "Complete body bounds force original height growth"
desc: "Paid originals at the same cut have comparable logarithmic heights, obstructing one specific small-moving-target substitution."
tags: []
sources: []
id: L13000
statement: |
  For a positive shortcut-three source n>=1, let X_t=T^t(n),
  P_t=3^s_t/2^t, and let q=E/A with E,A coprime positive integers. Write P_t q=N/a in lowest
  terms. If a<=C_a X_t^B and N/a<=C_v X_t, where C_a,C_v>0 and B>=0,
  then for H(q)=max(E,A),
  2^t/(C_a X_t^B)<=H(q)<=C_a max(1,C_v)2^t X_t^(B+1).
  For B=3/2 and fixed n,C_a,C_v, put
  alpha=log 2-(3/2)log(3/2)>0 and beta=log 2+(5/2)log(3/2).
  Every paid original has alpha t-O(1)<=log H(q)<=beta t+O(1).
  For any two rows satisfying the same fixed complete-body constants at
  the same cuts t tending to infinity, liminf log H(q_old)/log H(q_new)>=alpha/beta>0.
  If log X_t=o(t), both logarithmic heights equal t log 2+o(t), so their
  ratio tends to1. Replacing(E,A) by(E-nA,A) changes log height by O_n(1).
status: proved
tier: 0
depends_on: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Complete body bounds force original height growth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13000_paid_original_height_bounds/_proof|_proof]]: Exact reduction bounds original height above and below on every complete positive-source row.

***

**Standing.** Author-recorded, tier 0. The elementary [proof](_proof.md)
uses positivity of the actual affine source and complete local denominator
reduction. It does not use H2 or any logarithmic-form theorem.

The [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/canonical_targets|canonical-target analysis]]
uses this bound to test the small-height prerequisite for a moving target
chosen from another row paying at the same cut. It does not exclude other
moving-target encodings or acquire an AF successor.

## How to verify

Read the complete elementary proof. The companion exact arithmetic in
[[theory/g2_divergence/L13001_canonical_target_product_limits/evidence/_index|the canonical-product evidence]]
also checks the inequalities on all15 current/terminal bodies of one
complete witness and4923 arbitrary local rows; those samples are not the
proof of the quantified statement.

## Roadmap

The stated height bounds are complete. Turning full H2 and global leastness
into supported acquisition remains open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|source-exchange sketch]].
