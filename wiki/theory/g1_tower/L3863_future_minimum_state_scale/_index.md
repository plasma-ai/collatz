---
name: theory/g1_tower/L3863_future_minimum_state_scale
desc: Fixed-term concentration forces original odd banks to dominate the present depth at future-minimum H1 anchors.
tags: []
sources: []
id: L3863
statement: |
  Assume an actual positive shortcut orbit satisfies H1 and let c_s be
  its sufficiently late successive pd anchors, d_s their depths,
  x_(c_s)+1=2^d_s m_s, and e(c)=c+d_c. Put alpha=log2 3 and
  delta_0=1-3alpha/5. For every fixed k>=1 and
  0<epsilon<delta_0/alpha, with N_w=e(c_(s+k))-e(c_s), the
  fixed-term constant of L1452 gives
  (delta_0-alpha epsilon)N_w <= (1+epsilon)log2 m_s
  +epsilon alpha d_s+c(k,epsilon).
  Along anchors satisfying d_s=min_(j>=s)d_j, log2(m_s)/d_s tends
  to infinity. The bank m_s is the original odd part, not its outside
  part after ternary normalization. No ratio to the total depth of an
  unbounded following block or lower bound for source capacity is asserted.
status: proved
tier: 0
depends_on: [L1452, L1453]
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3863_future_minimum_state_scale

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3863_future_minimum_state_scale/_proof|_proof]]: Proof and exact scope of L3863.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated scope. No independent verification or proof of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the fixed-term concentration inequality and its fixed-dimensional constant]]. [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the two-fifths pd-exit depth inequality]].

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/_index|coupled-column argument]] states how this result changes the paid-transport construction and which cofinal inputs remain open. Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/_index|executable evidence]] reconstructs the finite witnesses and control charts; the general assertions rest on the written proof.

## Roadmap

The stated result is complete at author standing. The cofinal complete-norm and ranked-support estimates remain open in the linked research argument.
