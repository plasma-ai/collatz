---
name: theory/g1_tower/L3353_rectangular_odd_filters/evidence
desc: Exact rectangular image lattices, scalar filters, complete-gcd integer lifts, affine jets and actual positive, negative-sign and multiplier-five controls.
tags: []
sources: []
created: 2026-10-27T10:40:00Z
updated: 2026-10-27T10:50:26Z
---

# theory/g1_tower/L3353_rectangular_odd_filters/evidence

[[theory/g1_tower/L3353_rectangular_odd_filters/_index|..]]

[[theory/g1_tower/L3353_rectangular_odd_filters/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3353_rectangular_odd_filters/evidence/main.py`.
The default computation uses integer and rational arithmetic with
python-flint and the shared Checker harness. It takes approximately
one minute; `--quick` reduces the grids. Logarithms only report sizes.

The full run checks four one-deposit cuts through degree 64 for a=3,5
and both source signs; four exact residue/metric counterexamples;
the finite real-envelope/congruence separation; forty fixed-contact
spaces; forty-five affine-jet spaces; eight optimized scalar filters;
and two retained integer witnesses. Rank losses are recorded, never
treated as rank-two certificates. All actual controls must avoid
strict exclusion. Full contact, complete image saturation, metric,
guard and the original bank congruence are checked directly.

The only stored input, `assets/integer_lifts.json`, contains the exact
integer coefficients of two witness polynomials with their source
selectors and cuts. The driver regenerates those sources and
recomputes contact, both endpoints, the full odd gcd, and the
degree-nine filter. It does not trust stored successful output.
The first source selector uses the explicitly documented faster coded
family in
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|the rectangular sketch]];
the other is the actual shortcut orbit of 27.

`util/core.py` holds the rectangular and jet algorithms and the
deterministic source generators. It loads the exact two-dimensional
Gauss reduction and residue arithmetic retained with L3348 by a path
relative to itself. It is also used by L3354's critical-source checks.
Assertions have no evidential role: every verification runs with
explicit Checker calls even under `python -O`.

Finite checks establish no cofinal bound, and the grid does not
prove the all-order filter theorem; its proof is the owning argument.
