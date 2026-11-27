---
name: theory/g1_tower/L12377_strict_contact_image
desc: A full literal contact image can be smaller than its residue lattice.
tags: []
sources: []
id: L12377
statement: |
  For the positive shortcut source with original exit x0=62, C=63, w=2/3,
  F=1+2z^5+4z^6+8z^8+16z^11 modulo z^15, let K be the full integer
  lattice deg Q<=8, deg R<8, QF-R=0 modulo z^15, and let
  L={3^8(Q(w),R(w)):(Q,R) in K}. Its largest common binary value
  precision is E=20. Its odd saturation is
  S={(a,b) in Z^2:b+63a=2^20 a modulo 2^21}, which has index two in
  Lambda_20(63)={(a,b):b+63a=0 modulo 2^20}. In particular common
  value precision does not determine the odd-saturated complete contact image.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:25:42Z
---

# theory/g1_tower/L12377_strict_contact_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12377_strict_contact_image/_proof|_proof]]: A full literal contact image can be smaller than its residue lattice.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
and the declared finite evidence support only the stated scope. No
independent review, cofinal acquisition, or whole-L527 result is claimed.

**How to verify.** Read the proof and
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the exact evidence coverage]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py` from the repository root.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries|The complete-boundary analysis]]
explains its use and limits in the selected correction problem.

## Roadmap

The strict containment and its full-lattice witness are proved. Quantitative lifting in the actual image remains open.
