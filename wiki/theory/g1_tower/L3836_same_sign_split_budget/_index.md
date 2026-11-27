---
name: theory/g1_tower/L3836_same_sign_split_budget
desc: Same-sign phase splitting has an exact full-norm price and gains only sublinearly with sublinear split count and linear initial common phase.
tags: []
sources: []
id: L3836
statement: |
  Write out_q(n)=|n|/(2^v2(n) q^vq(n)). For an integer zero
  relation with nonzero coordinates, let g be its full gcd,
  H=max_i |x_i/g|, W=product_i out_q(x_i/g), R=H/W and
  Phi=log2(R). Nondegenerate means no nonempty proper zero subsum.
  Let q in {3,5} and let a nonzero integer zero relation have a
  distinguished endpoint. A split replaces another coordinate t by
  t/q^h and t-t/q^h, where 1<=h<=vq(t). Write c=out_q(t),
  d=out_q(g) for the old full gcd, r for the decrease of its common
  q valuation, and M,M' for the old and new raw maximum magnitudes.
  Then Phi'-Phi=log2(M'/M)+log2(q)r-log2(c/d)-log2(out_q(q^h-1)).
  The outside gcd and the common dyadic valuation are unchanged.
  If P is the initial common q valuation, any number of splits gains
  at most log2(q)P. For s>=1 splits the gain is also at most
  s(3+log2^+(P/s)). Thus P=O(N), s=o(N) imply gain<=o(N).
  These bounds do not cover opposite-sign splits or later regrouping.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# theory/g1_tower/L3836_same_sign_split_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3836_same_sign_split_budget/_proof|_proof]]: Proof and scope of L3836.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the statement above; it supplies no proof of L527 and no independent
verification of an imported arithmetic theorem.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport sketch]] explains the role of
this result and the remaining support-dependent norm-loss gap.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite evidence]] checks the stated algebraic
identities, retained integer examples and controls, within its declared domains.

## Roadmap

No gap remains in this split class. A signed operation changing coefficients or regrouping its pieces must be priced separately.
