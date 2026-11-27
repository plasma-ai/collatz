---
name: theory/spine_potential/paid_excursion/L12954_current_block_energy_payment
title: "L12954: A current block pays every finite-bank row energy"
desc: "A current block pays every finite-bank row energy."
tags: []
sources: []
id: L12954
statement: |
  For every ordinary positive source m and fixed finite width K, there is
  a finite constant C_(m,K) such that every feasible row addition within a
  coefficient-live paid record obeys E_(h+1,K)-E_(h,K)<=C_(m,K) h_h, with
  u_j=j+1 and the complete normalized source constraints of L12953.
status: refuted
tier: 0
depends_on: [L12953]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:29:55Z
---

# L12954: A current block pays every finite-bank row energy

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12954_current_block_energy_payment/_refutation|_refutation]]: A current block pays every finite-bank row energy.

***

The [complete author argument](_refutation.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953 defines and exactly computes the paid row energy]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The finite-bank assertion is refuted. Full overlap and adaptive width payment remain available in L12956. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
