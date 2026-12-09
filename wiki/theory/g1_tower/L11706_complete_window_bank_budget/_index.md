---
name: theory/g1_tower/L11706_complete_window_bank_budget
desc: |
  Fixed complete windows force large banks at comparable depths without an internal-burst bound.
tags: []
sources: []
id: L11706
statement: |
  For the shortcut 3x+1 map on a positive-integer orbit, select r+1 odd-run
  anchors with initial depths d_i and positive odd banks u_i. Write G_i for
  the stretch length after the i-th run and before the next selected anchor,
  o_i for its internal odd count, D_i=d_i+o_i and k_i=G_i+d_(i+1).
  Assume positive clearance 2G_i<3d_(i+1) on the r complete rows. Let
  alpha=log2(3), beta=(5-3alpha)/2 and F=sum_(i=0)^(r-1)d_(i+1).
  For every fixed r>=1 and epsilon>0 there is an ineffective constant
  C_(r,epsilon), uniform over all these integer orbits and selections, with
  [beta-(5/2)alpha epsilon]F <= (1+epsilon)log2 u_0
  +alpha epsilon d_0+C_(r,epsilon). No uniformity as r grows is claimed.
  Consequently, along a fixed orbit's selected anchors with depths tending
  to infinity and eventual positive clearance, if a fixed kappa>0 makes
  d_(a+l)>=kappa d_a eventually for every fixed l>=1, then
  log2 u_a/d_a tends to infinity. This holds cofinally at future-minimum
  depths. Every sufficiently late anchor with log2 u_a<=alpha d_a has
  some 1<=l<=28 with d_(a+l)<d_a/2. Internal odd counts are unrestricted.
  The proof consumes the published fixed-dimensional input in L1452.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L1452
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11706_complete_window_bank_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11706_complete_window_bank_budget/_proof|_proof]]: Author proof of L11706 with its full arithmetic scope and controls.

***

**Standing.** Author-recorded proof, tier0, using the published
fixed-dimensional input stated and sourced in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_proof|L1452]].
No independent verification is recorded.

The [proof](_proof.md) pays every complete carry and keeps the starting
bank height. It strengthens the useful local restriction to arbitrary
internal bursts. The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/epoch_banks|epoch application]] still needs control of weighted
thin spikes or arithmetic refunds, as well as heights and block counts.
The positive rational spike model there is outside the integer domain.

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/_index|finite evidence]] checks the complete inequalities and controls;
it neither computes the ineffective constant nor proves the asymptotic
consequences by sampling. No general H1 exclusion is asserted.

## Roadmap

The stated complete-window bank budget is closed at author standing (tier 0, using the published fixed-dimensional input of L1452; no independent review or Lean formalization). Controlling weighted thin spikes, arithmetic refunds, heights, and block counts in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/epoch_banks|the epoch-banks analysis]] remains open.
