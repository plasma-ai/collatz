---
name: research/models_computation/truncated_spectral_ladder_l495/doors/transfer_the_gap
desc: |
  Dormant door: transfer the per-rung m = 3 vs m = 5 gap from the
  periodic truncated family to the true aperiodic words. L495
  certifies rate separation at every shared rung, and the placement
  rows show each m = 3 periodic interval at a shared rung sitting
  strictly inside the m = 3 true-word bracket -- but no
  periodic-vs-aperiodic inequality is claimed. The missing mechanism
  is the same one L494's pin_the_aperiodic_rate door names.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T21:11:51Z
---

# research/models_computation/truncated_spectral_ladder_l495/doors/transfer_the_gap

[[research/models_computation/truncated_spectral_ladder_l495/doors/_index|..]]

***

**Dormant.** The per-rung gap (iv) reproduces the direction
of the full m = 3 vs m = 5 survival separation inside the truncated
periodic family at every shared rung, with exact constants. The
temptation is to read this as evidence that the aperiodic rates
separate the same way -- and the claim refuses it: the gap rows
compare periodic Perron roots, the aperiodic growth is a Lyapunov
exponent of the Sturmian-driven cocycle, and no comparison mechanism
between the two families is on the record. This is the same missing
mechanism as the pin_the_aperiodic_rate program on
[[theory/models_computation/L494_cf_spectral_family/_index|L494]]; this
door is its gap-shaped instance.

What the placement rows contribute is a sharper target: at every
rung E of the 41/65 ladder shared with the m = 3 bracket family
(E in {2, 4, 5, 6, 7, 8, 16}) the per-step periodic interval lies
strictly inside the certified m = 3 true-word bracket (lower
endpoint below, upper endpoint above). So a transfer mechanism does
not need to control the aperiodic rate absolutely -- it needs only
to certify that the aperiodic per-step rate of each rig respects the
ordering the periodic flagship rungs display. The certified
true-word brackets do not display it yet: in
[[theory/models_computation/L115_bounded_excess_fragments/_index|L115]]'s
rows (m = 3 at L = 512, m = 5 at L = 256) the m = 3 upper bracket
39/20 lies above the m = 5 lower bracket 19/10 at E = 8 and 16, and
the two meet at 7/4 at E = 2; only E = 4 (28/15 < 15/8) separates.
Routes: a two-sided squeeze that certifies the m = 5
true-word lower bracket above the m = 3 true-word upper bracket at
a common window length (a purely finite computation on the fragment
family, if the brackets tighten enough with L); or slope-continuity
of the periodic family along the convergents of each rig, which
with the strict rung monotonicity here would order the two rigs'
sups. A failed attempt at either should record exactly which
bracket refused to tighten, since that constant is then the
obstruction.
