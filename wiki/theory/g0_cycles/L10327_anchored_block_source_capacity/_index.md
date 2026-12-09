---
name: theory/g0_cycles/L10327_anchored_block_source_capacity
desc: Three low consecutive block boundaries force a repeated singleton source class for every two-block schedule in an explicit adaptive-depth range.
tags: []
sources: []
id: L10327
statement: |
  Let P,Q be the 143- and 38-letter words in the retained L10323
  blocks.json asset, and B0=P 1^120 44 Q, B1=P 1^120 45 Q.
  Let W be any nonempty concatenation of these blocks whose literal
  positive unit cycle is simple, is above one and has rho<1.
  Put H=K/[3(1-rho)] and t=ceil(log2 H)+1. If 38<=t<=565,
  no injective assignment p_i in {r_i+j M_i: j>=0, r_i+j M_i<=y_i}
  exists, where r_i and M_i are the least ordinary source and modulus
  of its actual depth-t outgoing window. In particular such a word
  cannot be an ordinary integer cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:25:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L10327_anchored_block_source_capacity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10327_anchored_block_source_capacity/_proof|_proof]]: A global minimum and a two-class capacity cut exclude all anchored block schedules in the stated depth band.

[[theory/g0_cycles/L10327_anchored_block_source_capacity/evidence/_index|evidence/]]: Exact finite constants and diagnostic witnesses for the anchored-block capacity argument.

***

**Standing.** Author-recorded proof with exact finite constant checks,
tier 0. No independent verification is claimed.

The [[theory/g0_cycles/L10327_anchored_block_source_capacity/_proof|proof]] covers every block count and schedule in the stated depth range.
The [[theory/g0_cycles/L10327_anchored_block_source_capacity/evidence/_index|evidence]] checks its constants, the fixed-prefix one-excursion obstruction,
and the separate relative-slack diagnostics used to assess repairs.

This is a restricted language exclusion. It does not prove the
[[theory/g0_cycles/L10326_least_cycle_flat_record/_index|least ordinary cycle supplier]] or any whole-cycle exclusion.

## Roadmap

The stated restricted-language exclusion is closed at author standing (tier 0; no independent adversarial review or Lean formalization). Extending coverage beyond this adaptive-depth two-block range toward [[theory/g0_cycles/L10326_least_cycle_flat_record/_index|the unrestricted least-cycle flat-record supplier L10326]] remains open.
