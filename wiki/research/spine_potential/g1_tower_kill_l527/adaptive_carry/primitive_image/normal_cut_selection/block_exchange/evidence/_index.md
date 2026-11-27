---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence
desc: Reconstructs complete finite minima, integral lifts, dual controls and block matrix certificates with exact arithmetic.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:17:24Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/main.py

The environment uses the declared Python dependencies, including
python-flint. The helpers consume the retained normal-cut module and
weighted-median selector by repository-relative paths. Integer and
rational comparisons decide every obligation; floating values are
diagnostic and excluded from certificate comparisons.

The default checks five saturated coefficient/image cases, nine block
cases, three integer/sign/multiplier controls, 105 fixed-norm comparisons,
six geometric-depth certificates and small complete-minimum controls.
The optional --quick omits only the three largest block ranges.
The exact input coverage is checked in main.py. Expected runtime is
on the order of a minute for the full check, depending on the host.

The assets retain exact word parameters, selected integer pairs,
full-content data, charts and rational comparison witnesses.
The checker reconstructs the coefficient modules, verifies the lifts
and full gcds, checks source congruences, exhausts the finite
transverse search for each minimum, and checks the matrix inequalities.
No cached success output is used. Failure checks use the shared Checker
and remain active under python -O.

The finite normal-cut identities and minimization argument are the
mathematical bridge to the claimed finite comparisons. The universal
norm and transport statements have separate prose proofs.
No execution proves cofinal contraction, an all-H1 supplier, or the
positive-integer realization of any formal word. Standing is author-recorded.
