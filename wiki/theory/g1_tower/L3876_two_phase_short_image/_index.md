---
name: theory/g1_tower/L3876_two_phase_short_image
desc: Two shifted stair approximants make the adjacent determinant nontrivial, and three short image vectors give a paid nonzero pair.
tags: []
sources: []
id: L3876
statement: >
  For q in {3,5}, t=2/q, F(X)=sum t^floor(s^2/4) X^s, integers r>=1, m>=n>=r+2 and m>=r+4, the rational space of pairs deg Q<=n, deg P<m, ord_0(QF-P)>=m+r has a two-phase original-source evaluation image on which the adjacent 2 by 2 determinant is not identically zero. In its weighted integer image lattice of rank d, put k=min(d,3). Some vector of infinity norm at most 2 lambda_k has nonzero determinant. With the common weighted valuation nu defined in the proof, its two fully primitive forms each have gain at least nu-log2(2 lambda_k). No useful cofinal bound on lambda_k is asserted.
status: proved
tier: 0
depends_on: [L3875]
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# theory/g1_tower/L3876_two_phase_short_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3876_two_phase_short_image/_proof|_proof]]: Two shifted stair approximants make the adjacent determinant nontrivial, and three short image vectors give a paid nonzero pair.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
whole-pillar conclusion is claimed. The [proof](_proof.md) states every
normalization and the scope of the remaining price gap.

**How to verify.** Read the proof and run the
[evidence entry point](../../../research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/evidence/main.py).
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/_index|evaluated transport argument]]
connects the result to the complete H1 sketch and its controls.

## Roadmap

The stated result is complete at author standing. A useful cofinal upper
bound on lambda_k remains open.
