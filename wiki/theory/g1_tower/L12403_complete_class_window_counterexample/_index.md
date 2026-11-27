---
name: theory/g1_tower/L12403_complete_class_window_counterexample
desc: A full odd-dual witness defeats a narrow reset window; paid grade and weighted repairs give finite certificates.
tags: []
sources: []
id: L12403
statement: |
  For the complete literal source of O^(4i+8) E (OE)^(i-1)
  followed by EO when i is a power of two and by OE otherwise, use its one formal
  two-adic seed C. At n=G=656,N=1302,t=1532, in the full joint
  metric with coefficient weight 2^G and unchanged image 3^G(Q(2/3),R(2/3)),
  the complete odd-dual potential satisfies Theta<2^(-34).
  At the same N,t and n=G=661 a complete basis certifies Theta>=2^339.
  In L12402's weighted metric at n=656 the full-basis bound is Theta>=2^80.
  Complete primitive affine images have bit margins 87,149,158 for,
  respectively, the power-of-two source at (656,1302), Thue-Morse forcing
  at (447,884), and zero forcing at (209,408). Their full coefficient
  witnesses and all original image contents are retained and replayed.
  Each finite witness also has a single positive 4095-step parity realizer.
  These results refute the specified uniform narrow-window assertion,
  not eventual adaptive selection or L527.
status: proved
tier: 0
depends_on: [L12400, L12402]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T05:08:16Z
---

# theory/g1_tower/L12403_complete_class_window_counterexample

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12403_complete_class_window_counterexample/_proof|_proof]]: Complete saturated kernels and exact Gram witnesses certify the narrow-window failure and its paid finite repairs.

***

Author-recorded, with no independent or formal verification claim. The
exact argument is in [_proof.md](_proof.md). No whole-L527 conclusion follows.

**Dependency roles.** [[theory/g1_tower/L12400_translated_reset_obligations/_index|L12400 defines the original perturbed source and its exact formal seed]]. [[theory/g1_tower/L12402_weighted_complete_prefix_transport/_index|L12402 supplies the complete-basis lower bound and its weighted integer consumer]].

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|nonstationary selection sketch]] states the role of this
result and the remaining arbitrary-H1 supplier. Its
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|evidence owner]] gives the complete replay domain.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/main.py`.

## Roadmap

The stated result is closed at author scope. The linked sketch keeps
adaptive original-source selection and its nonvanishing/content prices open.
