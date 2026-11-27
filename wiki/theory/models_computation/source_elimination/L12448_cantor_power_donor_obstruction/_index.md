---
name: theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction
title: "Cantor obstructions to affine power-donor acquisition"
desc: "A two-block negative shadow set defeats all affine power-donor identities while leaving ordinary exponential intersection open."
tags: []
sources: []
id: L12448
statement: >-
  There is a Cantor set of z in 9+16 Z_2 whose source z-10 has parity language formed from O^4 E and O^8 E, for which no finite source prefix and any finite donor word starting at 3^k z-1, k any integer, give an affine identity in z, even with unequal clocks. Uncountably many nonrational points in this set have no numerical merger with any such donor. A separate infinite family of distinct rational obstruction points is z_a=9-16*3^(a-4)/(3^a-2^(a+1)), a>=4, whose native source has prefix O^4 E followed by the periodic word O^a E; these likewise have no power-donor merger. No positive ordinary power z=3^A is asserted to lie in either exceptional set.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Cantor obstructions to affine power-donor acquisition

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/_proof|_proof]]: A two-block negative shadow set defeats all affine power-donor identities while leaving ordinary exponential intersection open.

[[theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/evidence/_index|evidence/]]: Checks exact inverse intervals, 31 periodic words, rational separators and transported native fixture prefixes; the infinite Cantor and ordinary-scope arguments are in the proof.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** The Cantor and rational constructions are derived directly. Packet constants occur only in the explicitly bounded prefix checks.

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12448_cantor_power_donor_obstruction/evidence/main.py
```

Checks exact inverse intervals, 31 periodic words, rational separators and transported native fixture prefixes; the infinite Cantor and ordinary-scope arguments are in the proof. Successful execution confers no independent verification tier.
