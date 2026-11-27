---
name: theory/g1_tower/L3782_general_toll_grouping_charge
desc: |
  Arbitrary positive grouping of complete reset tolls requires an exact ternary
  cancellation charge; a seed-45 family defeats the toll-only replacement.
tags: []
sources: []
id: L3782
statement: |
  For k>=1 complete selected-anchor resets of one positive integer shortcut-T
  orbit, write X=2^K m_k=3^D M+sum_(i<k)2^beta_i 3^alpha_i A_i,
  D_i=d_i+o_i, K_i=G_i+d_(i+1), D=sum D_i, K=sum K_i,
  alpha_i=sum_(h>i)D_h and beta_i=sum_(h<i)K_h. Partition these k+1
  positive terms into r>=2 nonempty groups with sums y_G. Put C=gcd y_G,
  q=v2(C), g=out(C), B_raw=q+sum_G log_2 out(y_G), and
  B_prim=q+sum_G log_2 out(y_G/C). Let b be the last carry index in the
  bank group, or -1 if that group is the singleton bank; for each carry-only
  group let a_G,b_G be its first and last indices. Set U={a_G:a_G>b} and
  Gamma=sum_(carry-only G)(v3(y_G)-alpha_(b_G)), plus
  v3(y_bank)-alpha_b when b>=0. Then B_prim=B_raw-r log_2 g and
  2^B_raw 3^Gamma>=out(M)3^(D-sum_(i in U)D_i)product_(carry-only G)A_(a_G).
  In particular B_raw>=log_2 out(M)+log_2(3)(D-sum_(i in U)d_i-Gamma),
  with |U|<=r-1. Replacing Gamma by sum_i v3(A_i) in the weaker bound
  with uncovered D_i is false on actual positive integer chains.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# theory/g1_tower/L3782_general_toll_grouping_charge

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3782_general_toll_grouping_charge/_proof|_proof]]: Unique dyadic minima, interval coverage, and an actual-integer cancellation counterfamily.

***

The [proof](_proof.md) retains the actual group cancellation and the full
tolls. It proves the inequality and gives an exact infinite family of finite
counterexamples to the smaller charge. The smallest is the orbit interval
starting at 45. It is not a counterexample to H1 or to L527.

**Standing.** Author-recorded proof and counterfamily, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|shared
exact evidence]] replays arbitrary partitions, the seed-45 family and deeper
actual controls. It does not independently verify the universal argument.

The distinct normalized charge in
[[theory/g1_tower/L3780_original_source_normal_form/_index|L3780's paid normal
form]] can be eliminated by bounded original-prefix absorption. That result
does not make the raw Gamma here bounded or dispensable.

## Roadmap

The displayed inequality and counterfamily are closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|joint-clock
sketch]] retains the unproved arithmetic supplier needed to use adaptive
grouping toward L527.
