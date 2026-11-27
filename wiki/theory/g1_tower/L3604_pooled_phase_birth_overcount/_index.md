---
name: theory/g1_tower/L3604_pooled_phase_birth_overcount
desc: Fully deep positive-integer pd intervals create arbitrarily large pooled phase-layer mass relative to elapsed time and initial height, while the displayed records share one ternary head.
tags: []
sources: []
id: L3604
statement: |
  Fix an integer s>=0 and kappa=1/100. Let ell(B;a,K) be the length
  of the maximal binary one-run of 3^a B-1 ending at bit K-1, or zero
  if there is no such run. For a pd exit interval with odd count d,
  elapsed time k=d+1 and banks B0,B1, pool over all h>=d and J>k
  the integer layers v>s+kappa*h with
  ell(B0;h,J)<v<=ell(B1;h-d,J-k). There is no universal constant C
  bounding this pool by C*(log2 B0+k+1), even on positive-integer
  intervals whose first three consecutive pd anchors all have depth d
  and whose least pd depth through the middle exit tends to infinity.
  For every integer d>=8 there is an unbounded admissible set of L
  in the exhibited family; at least floor(L/8)+1 displayed phases each
  create more than d/2-2 layers, while log2 B0+k=L+O_d(1).
  Those displayed records all lie on one ternary multiplication ray at
  each endpoint. This does not refute an arbitrary finite original-bank
  charge or a cofinal estimate restricted to one H1 orbit. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3580, L3601]
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3604_pooled_phase_birth_overcount

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3604_pooled_phase_birth_overcount/_proof|_proof]]: A simple rational shadow certifies three deep integer pd anchors, and a resonant ray gives a linear layer gain at linearly many phases.

[[theory/g1_tower/L3604_pooled_phase_birth_overcount/evidence/_index|evidence/]]: Exact admissible exponent classes, rational shadows, and binary layer gains for the pooled-birth family.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses the
fixed-dimensional sparse-tail estimate proved in the
[[theory/g1_tower/L3601_price_area_pd_counterfamily/_proof|distant-tail
section of L3601]]. Its admissible large-parameter threshold is ineffective.

This is a test of the pooling step in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|sampled
creation argument]]. It counts actual rank-one new layers in the displayed
phases, but counts those phases separately. Charging only one selected
phase or identifying their common ternary head lies outside the conclusion.

**How to verify.** Read the full integer-tail and layer-count argument,
then run the [[theory/g1_tower/L3604_pooled_phase_birth_overcount/evidence/_index|exact
symbolic checks]]. The finite tests do not instantiate the ineffective
large positive-integer threshold.

## Roadmap

The universal linear-height pool bound is false. A paid estimate using
one fixed original bank and its full finite capacity remains open.
