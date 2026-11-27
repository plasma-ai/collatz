---
name: theory/g2_divergence/L4050_signed_terminal_bank_denominator
title: Signed terminal banks retain the previous base-three denominator
desc: An exact signed telescope retains its positive endpoint and has a reduced denominator of order three determined by the entire preceding odd count.
tags: []
sources: []
id: L4050
statement: |
  Let w be a finite word over {2,3}, T=sum(d+1), O=sum d,
  E(empty)=0, and E(wd)=3^d E(w)+2^(T(w)+d). Put
  (c_2,h_2)=(1,4), (c_3,h_3)=(11,8), F_d(y)=c_d y+h_d,
  and A(w,d)=1-22(c_d E(w)+h_d 2^T)/(7 c_d 3^O).
  The target is unchanged when a block of its current depth is
  appended. Switches follow nonempty runs. A switch at prefix (T,O) changes the target by
  epsilon*(72/7)*2^T/3^O, where epsilon=1 for 2 to 3 and
  epsilon=-1 for 3 to 2. Starting at depth d, the target is the
  initial value -81/7 for d=2 or -9/7 for d=3 plus these changes.
  Every target lies in [-81/7,-9/7]. Immediately after any switch,
  v_3(A)=2-O and its reduced positive denominator is either
  3^(O-2) or 7*3^(O-2). Thus its rational height H satisfies
  (9/7)*3^(O-2) <= H(A) <= 81*3^(O-2).
  Every such target is multiplicatively independent of 3.
  For an actual positive integer history in D={z>=4:v_2(z) in
  {2,3}}, 2^T y=3^O Z+E and U=1+22Z/7 give the exact bank
  U=A(w,d)+22*2^T*F_d(y)/(7*c_d*3^O), with a positive terminal
  term in [U+9/7,U+81/7]. At a switch the old target satisfies
  v_2(U-A_old)=T+3; the new target has valuation
  T+1+v_2(F_new(y)). A switch at the terminal D anchor can be
  included without counting an additional accepted block.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Signed terminal banks retain the previous base-three denominator

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_proof|_proof]]: Affine conjugation gives the telescope; a unique smallest three-adic valuation prevents cancellation.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[proof](_proof.md) is elementary and covers arbitrary finite words. No
independent verification or all-parameter future bound is asserted.

The result identifies the precise obstruction to reducing the height of
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/_index|a cumulative signed target]].
It supplements the frozen targets used in
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024's runwise estimates]];
it does not refute constructions using other combinations of orbit forms.

## Roadmap

The identity, denominator, and independence statements are proved. Grouping
signed summands cannot reduce their sum's previous-height cost. A bound on
arbitrarily many runs for the exact power family remains open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|power-specific repair]].

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|exact evidence entry point]]
checks all 8190 formal words of one through twelve blocks and two full
positive-integer family histories. These finite checks supplement the
all-length algebraic proof.
