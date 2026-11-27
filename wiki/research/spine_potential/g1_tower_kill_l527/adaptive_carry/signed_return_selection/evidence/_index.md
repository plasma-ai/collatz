---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/evidence
desc: |
  Exact weighted-phase kernel and affine-image tests, retained root checks,
  and explicitly finite exploratory period profiles on diffuse H1 words.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/evidence/main.py
```

The default run performs the complete stated finite tests and normally
takes seconds to a few minutes. It writes no output files. Dependencies
are the repository environment including SymPy, the word and checking
helpers under L3100, and the actual retained L1451 evidence module and
`witnesses.json`. Paths resolve from this file, not a private checkout.

The root check recomputes all six L1451 affine images and their primitive
single-form bounds from the retained words and coefficient vectors. The
weighted tests construct the three-phase weights `(19683,17710,19683)`
at starting depth twelve, then the complete four-phase integer kernels
at anchor indices 12, 20 and 40 of the linear depth ramp. They verify
the carry equations, exact image reduction, finite actual lifts and
primitive divisibility. Gauss reduction preserves the image lattice;
it does not optimize the later direction-dependent primitive gcd.

The period profile uses 100 blocks of each explicitly generated diffuse
and shallow-burst word, starts zero through 1200 in increments of twenty,
and window lengths one through 1200. Its 61 starts per word and the suffix
agreement of displayed candidates are checked. The logarithmic ranking
is exploratory floating-point output, not an exact maximum certificate.
In particular its negative late values refute no all-length or eventual
supplier. All carry, kernel, root and divisibility checks use exact
arithmetic and remain active under `python -O`.

The [mathematical account](../_index.md) distinguishes the complete
restricted-family proofs from these finite repair attempts. No independent
verification or infinite integer realization is claimed.
