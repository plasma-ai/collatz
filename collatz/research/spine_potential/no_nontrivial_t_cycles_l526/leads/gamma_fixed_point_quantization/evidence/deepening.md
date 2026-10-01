---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/gamma_fixed_point_quantization/evidence/deepening
title: 'Deepening: can rotations be upgraded to a dihedral quantum?'
desc: |
  The dihedral-upgrade kill: word reversal does not preserve closure
  at twin (7,11); rotations remain the only exhibited admissible
  symmetry.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Deepening: can rotations be upgraded to a dihedral quantum?

***

The cheapest possible enlargement of the admissible symmetry group is word
reversal: if reversal preserved the closure fiber, rotations and reflections
would give a dihedral action and might double the (A)-quantum.  Because the
fiber is rotation-invariant, failure of raw reversal also rules out every
reflection `rotation^j o reversal`.

`symmetry_deepening.py` exhausts all coprime, nondegenerate cells with
`2 <= A <= max-A`, enumerates their exact L2 closure fibers, and checks this
condition.  A failure is a structural counterexample to the dihedral upgrade,
not a counterexample to cyclic quantization or to an enrichment with new
states.

