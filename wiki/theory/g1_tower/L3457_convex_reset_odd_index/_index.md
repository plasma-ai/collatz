---
name: theory/g1_tower/L3457_convex_reset_odd_index
desc: A complete positive binary reset prefix with increasing depth gaps has odd evaluation index five, refuting convex-support odd saturation.
tags: []
sources: []
id: L3457
statement: |
  For Phi=1+2X^9+4X^23+8X^40+16X^61+O(X^87), the full integral
  contact module at D=37,L=74 has a primitive rank-two basis of
  coefficient heights 4 and 60 with Casoratian -160X^74. Its full
  image at x=2/3 has index 5*2^79 and common source precision 79.
  Both basis rows have paid output |A|+243|B|<2^79. The source is
  the initial segment of the determinant-defined binary calibration
  and is realized by one positive shortcut-T prefix with depths
  (5,9,14,17,21,26), five gaps one, and original bank
  930917798565159894860809157. Thus increasing reset support gaps
  do not imply odd-saturated integral evaluation images. No infinite
  positive realization of the binary calibration is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3457_convex_reset_odd_index

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3457_convex_reset_odd_index/_proof|_proof]]: A two-row primitive coefficient basis and its exact Casoratian certify the full odd-index counterexample on an actual positive prefix.

[[theory/g1_tower/L3457_convex_reset_odd_index/evidence/_index|evidence/]]: Explicit full coefficient basis, Casoratian, paid norms and a positive shortcut-T prefix realizing the odd index five.

***

**Standing.** Author-recorded exact finite proof, tier 0.

The [_proof.md](_proof.md) displays the coefficient basis, a nonzero
constraint minor, its unit coordinate minor, and the exact Casoratian.
The full integer module is used, not just a sublattice with a large index.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3457_convex_reset_odd_index/evidence/main.py`.
The driver verifies the complete kernel, both paid norms and every shortcut
step of the retained positive bank.

## Roadmap

This refutes a convex-gap extension of the odd-unit shortcut in the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|contact sketch]].
[[theory/g1_tower/L3453_contact_defect_image_update/_index|L3453 retains the factor five in its exact contact update]], whose scalar defects here are
$\alpha(37,73)=32$ and $2\alpha(36,73)=320$.
[[theory/g1_tower/L3455_real_tail_lift_bound/_index|L3455 gives an affordable source-aligned lift at the same cut]], so the odd factor does not itself close the route.
