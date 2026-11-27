---
name: theory/g1_tower/L3788_terminating_deep_pd_runs
desc: Terminating positive integers realize arbitrarily long constant-depth pd-anchor segments with all intervening pd depths uniformly deep.
tags: []
sources: []
id: L3788
statement: |
  For every integer theta>=2 and k>=1 there is a positive odd bank M
  such that x=2^theta M-1 has shortcut-T parity word (1^theta 0)^k 1^theta 0^G
  for some G>=3 and then reaches the 1,2 cycle. The anchors
  c_i=i(theta+1), 0<=i<=k, are globally present-dominated (pd), and the
  first k odd-run exits are not pd. Within each of the first k odd runs,
  position j (0<=j<theta) is pd exactly when 5j<=2theta+2.
  Thus every pd depth before c_k is at least ceil((3theta-2)/5).
  Consequently no bound depending only on a depth threshold can bound the
  length of all finite consecutive deep pd segments on terminating positive
  integer orbits. The source M depends on theta and k; no infinite H1
  positive integer or refutation of L527 is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3788_terminating_deep_pd_runs

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3788_terminating_deep_pd_runs/_proof|_proof]]: Terminating positive integers realize arbitrarily long constant-depth pd-anchor segments with all intervening pd depths uniformly deep.

***

The construction refutes a source-independent bounded-count repair. It preserves all joining banks and explicitly pays a source that varies with the finite length.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**How to verify.** Read the [proof](_proof.md) and replay the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/_index|exact controls with their stated finite scope]].

## Roadmap

The stated proposition is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|uniform cycle-loss supplier]] remains open.
