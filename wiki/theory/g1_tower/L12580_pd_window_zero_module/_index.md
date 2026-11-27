---
name: theory/g1_tower/L12580_pd_window_zero_module
title: "Old-cap pd-window transfer can vanish cofinally"
desc: |
  A literal bounded-mass H1 word has zero old-cap window lattices and uniformly bounded fresh positive forms.
tags: []
sources: []
id: L12580
statement: |
  For the binary word beginning with eight odd letters and recursively appending (0 11)^(U_i) 0 1^(2U_i+2i+4), where U_1=8 is the odd count at the first deep-run endpoint, put m_i=U_i/2+1 and Delta_i=m_(i+1)-m_i. The word has full H1 and finite complete literal mass at rho=2/3. At every consecutive pair of these endpoints, the entire integral lattice with caps (m_i-1,m_i-2,m_i-2) and contact 2m_i-2+Delta_i is zero. Nevertheless the fresh forms (qX-p)^2 defined in the proof are native at m_(i+1), have nonzero positive-cone images and uniformly bounded full weighted norm. No ordinary infinite realizer is asserted.
status: proved
tier: 0
depends_on: ["L12576"]
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:42:18Z
---

# Old-cap pd-window transfer can vanish cofinally

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12580_pd_window_zero_module/_proof|_proof]]: A literal bounded-mass H1 word has zero old-cap window lattices and uniformly bounded fresh positive forms.

***

The [proof](_proof.md) gives the stated result and its limitations.

**Standing.** Author-recorded, tier0. No independent review or formal-verification warrant is claimed.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the pd-depth problem]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/_index|The complete-fiber argument uses this result to keep the selected-price gap precise]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared exact replay retains the necessary finite inputs and witnesses]].

## Roadmap

The stated result is closed at author standing. The cofinal actual-H1 selected-price bound remains open.

**Dependency roles.** The interior-pd depth formula is supplied by [[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|L12576]].
