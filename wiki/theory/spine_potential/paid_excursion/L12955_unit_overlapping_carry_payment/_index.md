---
name: theory/spine_potential/paid_excursion/L12955_unit_overlapping_carry_payment
title: "L12955: Unit overlapping carry pays every finite-bank row energy"
desc: "Unit overlapping carry pays every finite-bank row energy."
tags: []
sources: []
id: L12955
statement: |
  For every ordinary positive source m, fixed finite width K and feasible
  row addition within a coefficient-live paid record, the complete Hilbert
  row energy with u_j=j+1 obeys E_(h+1,K)-E_(h,K)<=I_h, where
  I_h=sum_(j=0)^K h_(h+j)/(j+1)^2 at the same original.
status: refuted
tier: 0
depends_on: [L12953]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:29:55Z
---

# L12955: Unit overlapping carry pays every finite-bank row energy

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12955_unit_overlapping_carry_payment/_refutation|_refutation]]: Unit overlapping carry pays every finite-bank row energy.

***

The [complete author argument](_refutation.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953 defines the full row energy and overlapping charge]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The unit finite-bank assertion is refuted. The retained complete widening repair leaves L12956 open. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
