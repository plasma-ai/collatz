---
name: research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence
desc: "Portable exact replay of record geometry, phase-algebra minors, unit repairs and complete interleaving controls."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-10-28T00:58:36Z
---

# research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence

[[research/g0_cycles/cyclic_lag_minors/closed_source_units/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py|main.py]]: ...

***

Run from the repository root, using the repository environment:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py
```

The same full coverage runs under `python -O`. Expected runtime is a few
minutes. The dependencies are Python integer and Fraction arithmetic,
SymPy and single-threaded python-flint from the declared environment.
All threshold decisions, determinant identities, closures and scope
counts use exact arithmetic. Floating displays and the numerical
sanity checks of real-height estimates are not a general-proof premise.

The driver uses shared Checker obligations, mandatory helper checks and
a fresh temporary subdirectory of ignored output/. It reconstructs all
intermediate results during that invocation; a saved success or JSON
output is never an input warrant. A failure returns nonzero even with
assertions disabled. The general proofs are the four linked claim proofs,
not a finite enumeration.

## Inputs and mathematical coverage

The source loader reads the original L2171 fixture and the modified,
third and interior-offset words retained under minimum_rooted_repairs
and sparse_green_minors. Their canonical paths are explicit in
util/sources.py. The basic words include 19/5 on (1,1,3), 5/7 on
(1,3), their ordinary offset clearings, positive 3x-1 through 5 and
17, their negative 3x+1 counterparts, and native 5x+1 through 13
and 17. No sign or multiplier is transferred across controls.

The exact input assets/controls.json retains the complete two-prefix
929-cancelling word, the B_165+2 word, all eighteen short binary
interleavings, the native high-offset source and the four selected unit
masks. These are witnesses and masks; their closure, properties and
values are reconstructed, not trusted from a discovery summary.

The full check covers:

- Every primitive odd necklace with K<=12 and the four smallest positive
  closure weights: 156331 words; exact record and gap-free order checks.
- The full modular-height identities, conductor-prime counterexample,
  three field norm resultants, regular phase minors, all 68850 adaptive
  cubics per large source, their declared quartic borders and clearings.
- All minors on the small controls and the 141 specified positive
  minimum-rooted necklaces of length two through seven; both singular
  four-block words; all full-phase and affine-minor identities.
- The twelve declared unit operators, the two exact prefix transfers,
  complete forcing-pivot cubic and quartic borders, and every listed
  mixed, signed and inverse-unit repair. All coefficients and raw
  degree-two/three/four offset costs are retained.
- All 2573 primitive positive-excess binary necklaces through length
  sixteen, including the ten separated and eighteen nonbalanced
  width-below-four cases; every small maximal cofactor and its gcd;
  the complete 27-state offset-5077565 control; all native controls;
  the four full 485-state sources and declared mixed-rank triangles.

Large sorted-gap tests evaluate actual gaps directly. They do not claim
to have computed every 483 by 483 cofactor. The general full-index
identity is proved in L2970 and directly checked on the small matrices.
No finite coverage assertion is upgraded to a uniform exclusion.
