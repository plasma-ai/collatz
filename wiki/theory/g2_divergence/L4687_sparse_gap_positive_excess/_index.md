---
name: theory/g2_divergence/L4687_sparse_gap_positive_excess
title: A reachable sparse-gap state with uniform positive carry excess
desc: A full future input-deposit bound and one actual output-even deposit exclude return to the displayed paid graph over an infinite gap alphabet.
tags: []
sources: []
id: L4687
statement: |
  Use T, I, W_r, Q and the original m=(129n-239)/256 of L4686.
  If a positive integer n begins Q W_16 W_S with S>=32 and then an
  infinite concatenation of W_r with r>=6, its actual pair at the
  cut after W_S has y+1=a_F(x+1)+b_F with
  a_F=43/6912 and b_F=569/576. Normalize P_x(0)=P_y(0)=1 at that cut,
  a_t=a_F P_y(t)/P_x(t), and b_t=y_t+1-a_t(x_t+1).
  For every later clock t>=2, b_t/P_y(t)>=10508/21459>0.
  At every subsequent complete W boundary,
  b_t/a_t>=24210432/307579>4. Hence no nonempty concatenation of
  these W_r returns the pair to any macro state of the L4686 graph,
  all of which have b/a<=4. If m diverges, b_t tends to positive
  infinity. If m does not diverge, b_t>1 eventually. Thus neither
  branch supplies cofinal b_t<=1, and a divergent m cannot supply
  cofinally bounded carry at this fixed comparison. Divergent H2
  output with unbounded carry and other paid comparisons are not excluded.
status: proved
tier: 0
depends_on: [L4686, L4676]
created: 2026-10-28T02:30:00Z
updated: 2026-10-28T02:45:41Z
---

# A reachable sparse-gap state with uniform positive carry excess

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4687_sparse_gap_positive_excess/_proof|_proof]]: The F branch has a positive lower bound on normalized carry, with exact tests of short gaps and a selected original bank.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
This is an obstruction to the displayed graph-return mechanism, not a
refutation of L528 or of the unrestricted original-source supplier.
The same proof records the precise scope of three attempted repairs.

**Dependency roles.**
[[theory/g2_divergence/L4686_guarded_sparse_gap_descent/_index|L4686 supplies the originally paid entrance and exact guarded reset recurrence]].
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 supplies finite normalized completion and multiplier growth on a divergent positive integer orbit]].
The positive-excess inequality itself is an exact finite-prefix identity
with a uniform bound on the entire future input deposit.

**Area frame.**
[[theory/g2_divergence/_index|The divergence chapter requires actual positive integers and complete futures]].

## How to verify

Read the infinite-alphabet argument and its original guards in the proof.
The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|shared exact sparse-gap evidence]]
also checks the five paid originals, the repeated-W5 state cycle and floor
inequality, and the mixed V/U positive-excess certificates.

## Roadmap

The stated obstruction is complete at author standing.
[[research/g2_original_source_carry/sparse_gap_descent|Other original comparisons, actual common futures, and full-depth estimates with unbounded carry remain open]].
