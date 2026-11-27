---
name: theory/g1_tower/L12563_selected_regeneration_certificates
title: Exact selected-class constructions and their finite obstructions
desc: |
  Whole-lattice dual counterexamples, fully paid positive identities, discriminant guards and one coherent affine regeneration with exact local evidence.
tags: []
sources: []
id: L12563
statement: |
  On the complete inputs and finite domains in the proof, the retained
  integral forms, whole lattice bases and rational duals satisfy all
  degree, contact, full-content, source-value and norm obligations.
  At m=33 the three-deposit source and its initial-even transform have
  first-class minimum greater than (4/3)^33 but later primitive escapes
  of norm less than one. At m=43 the two-deposit source and its
  initial-even transform have last weighted successive minimum greater
  than 2^37, certified by a dual outside the entire coefficient-evaluation
  span, while a first-class form costs less than 2^-20. The half-clock
  seeds (m,s)=(33,10),(43,13) belong to the same normalized affine class
  2^(-m)Phi_m=(4,2,2) modulo 5, have complete content one and norm
  less than (4/3)^m, and transport that class through every order 33
  to 56. The stated positive-weight, nonsquare-discriminant,
  captured-ball, cone-separation and rational cycle controls have exact
  certificates. These are finite results; no constructed upper price is
  asserted minimal, and no cofinal bound or actual positive H1 orbit
  is supplied.
status: proved
tier: 0
depends_on: [L12560, L12561, L12564]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# Exact selected-class constructions and their finite obstructions

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12563_selected_regeneration_certificates/_proof|_proof]]: Whole-lattice dual counterexamples, fully paid positive identities, discriminant guards and one coherent affine regeneration with exact local evidence.

[[theory/g1_tower/L12563_selected_regeneration_certificates/evidence/_index|evidence/]]: Optimization-free exact replay of entire lattices, dual pairings, positive weights, selected quadratic images and affine regeneration.

***

The [proof](_proof.md) gives the conventions, complete argument and scope.
This result is used in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/selected_regeneration|the selected-class regeneration sketch]].

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. The cofinal selected-price supplier and L527 remain open.

**How to verify.** Read the statement and [proof](_proof.md).

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L12563_selected_regeneration_certificates/evidence/main.py
~~~

The same command with python -O retains every check.
The [evidence contract](evidence/_index.md) states the input domain and limits.

## Roadmap

The stated result is established at author standing. It supplies no cofinal
price bound on one actual positive integer H1 source.
