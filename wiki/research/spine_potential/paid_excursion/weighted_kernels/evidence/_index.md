---
name: research/spine_potential/paid_excursion/weighted_kernels/evidence
title: "Weighted-kernel executable evidence"
desc: "Exact original trajectories, integer kernel saturation, normal-index cofactors, Pad\u00e9 pairs and Mahler auxiliaries with complete inputs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:45:21Z
---

# Weighted-kernel executable evidence

[[research/spine_potential/paid_excursion/weighted_kernels/_index|..]]

[[research/spine_potential/paid_excursion/weighted_kernels/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/weighted_kernels/evidence/main.py
```

Default and --quick check the same finite assets. The checker uses exact
integers, Fraction, SymPy and python-flint already present in the repository
environment. Expected runtime is under a few minutes. It writes no outputs.
All checks remain active under python -O; any failed obligation gives a
nonzero exit. No search transcript or saved success banner is evidence.

The assets retain the original trajectory data, selected and complete kernel
bases, primitive cofactor witnesses and delayed-index input, structured and
dense finite carry words, the scalar Padé controls, small counterexamples,
and Mahler auxiliary polynomials. The first-representative sparse search is
rerun to validate the exact search counts and its empty dense control.
Complete integer kernel bases are checked by independence and Smith normal
form saturation. Normal-width heights are checked as exact one-dimensional
minima. Every source and terminal state is replayed from its ordinary
original, including sign and multiplier controls.

Finite algebra checks can extend beyond a coefficient dip. They are not
assertions that the examples satisfy the infinite-survivor hypothesis.
The evidence does not prove nonrationality by computation, an asymptotic
height bound, a native exclusion or L529. The mathematical proofs and open
statements retain their separate author standing.
