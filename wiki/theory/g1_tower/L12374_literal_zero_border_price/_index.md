---
name: theory/g1_tower/L12374_literal_zero_border_price
desc: One zero-letter literal border raises every nonzero coefficient norm above 2^37 while its value index grows only by four.
tags: []
sources: []
id: L12374
statement: |
  Use the complete literal 3x+1 source from x0=65534, with C=65535 and w=2/3.
  Let K_(h,N) be the integral pairs of grade at most h having full contact
  order N with this source, and phi_h(Q,R)=3^h(CQ(w)+R(w)).
  At fixed grade h=17, K_(17,31) contains (z^16,z^16), of coefficient l1
  norm 2, whereas every nonzero element of K_(17,32) has coefficient l1
  norm at least 2^37. The source coefficients satisfy c15=2 and c31=0.
  The two value ideals are respectively 3*2^32 Z and 3*2^34 Z.
  Thus neither a zero newly appended source coefficient nor the binary
  value-index increase alone bounds the integral coefficient correction
  by that increase on this literal positive-integer fixture.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12374_literal_zero_border_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12374_literal_zero_border_price/_proof|_proof]]: One zero-letter literal border raises every nonzero coefficient norm above 2^37 while its value index grows only by four.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite evidence support the stated scope. No independent examination or
whole-L527 conclusion is claimed.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|declared exact evidence coverage]]. From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py`.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|The direct-quotient sketch]] explains
how this result affects the selected nonroot-value construction.

## Roadmap

The finite coefficient and value-index statements are closed. Source-specific bounds for selected inhomogeneous corrections remain open.
