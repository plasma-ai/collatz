---
name: theory/spine_potential/paid_excursion/L11393_two_unit_fejer_charge
title: "L11393: A two-unit per-level Fejer charge is false"
desc: "Exact rational kernel bounds refute the proposed charge at native 9/8 depths 12 and 16."
tags: []
sources: []
id: L11393
statement: |
  For the native parameters (p,q,r)=(9,8,0), define A_L,
  H_L and S_L as in L11391. For every L>=2,
  S_L<=S_(L-1)+2.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:00:52Z
---

# L11393: A two-unit per-level Fejer charge is false

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11393_two_unit_fejer_charge/_refutation|_refutation]]: Integer enclosures for Fejer masses, their primitive remainder, and an exact sharp-count jump.

***

The [refutation](_refutation.md) gives exact integer enclosures,
not a floating-point sign test. It also refutes the specific
primitive-frequency cap R<=kappa and the sharp-count proposal
of at most one new positive point per level.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|retained evidence]]
reconstructs all residues and bounds every kernel contribution
outward using integers. This is an author-recorded refutation;
no independent verification tier is asserted.

## Roadmap

The displayed assertion is false. The
[[theory/spine_potential/paid_excursion/L11394_native_signed_upper_estimate/_index|subcritical liminf upper estimate]],
an averaged charge, and an unspecified larger finite uniform bound
on the required off-diagonal remainders are not refuted by it.
