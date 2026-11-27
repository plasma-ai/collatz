---
name: research/models_computation/arithmetic_frieze/evidence
desc: "Exact symbolic mutation checks, complete native controls, finite seam eligibility and unbounded-coordinate local Plucker refutations."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# research/models_computation/arithmetic_frieze/evidence

[[research/models_computation/arithmetic_frieze/_index|..]]

[[research/models_computation/arithmetic_frieze/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

The driver uses integer and Fraction arithmetic and SymPy rational functions.
It needs the repository Python environment and no network, source PDF,
private paths, numerical optimization or external solver. Expected runtime
is a few minutes. The default invocation runs every stated check; failures
produce a nonzero exit even under Python optimization.

The mathematical obligations checked are:

- All directed mutations of the cyclic LP pattern in ranks 2,3,4, including
  variable identities, polynomial updates, Laurent normalization and exact
  cluster counts.
- Complete native 3x-1 and 5x+1 controls, rational 3x+1 calibrations,
  the repeated terminal input and the positive nondyadic nonunit frieze.
- Literal path sweeps and complete product-gate, local-unit and coupled-gate
  words, with exact successful and failed decoder outputs.
- Full unit-moving pentagons and terminal pentagon, hexagon and octagon
  identities; symbolic terminal-exit formulas in ranks 2 through 4; and
  independent-set first-partner identities through cycle length 6.
- The signed native seam decoder and the integer eligibility bound through
  length 10000 for coefficient 3, with the coefficient-5 control admitted.
- All 4352 compatible short-Plucker incidences in L5625, using only exact
  integer interval contradictions. A case without a contradiction fails.
- All minors and prescribed coordinates of the positive 29->11->17 matrix
  in assets/plucker_29.json, and the five-column even-label counterexample.
- Full-basis telescoping, the trace -2 literal prefix, nonintegral control
  shears, and the frozen-coefficient rank-two stagnation examples.
- All six exact native trajectory tests after overlong seam translations,
  with explicit finite caps that fail if exhausted.

The matrix asset is an exact mathematical witness; its discovery transcript
is unnecessary and is not retained. Every other required input is embedded
in the driver or its local helpers. No success log is evidence.

These checks support the
[[research/models_computation/arithmetic_frieze/_index|arithmetic exchange argument]]
and L5620--L5625. General-rank statements use their written proofs, not a
finite extrapolation. Global enlarged Laurentness is an explicit conditional
input; global positivity and the smaller positive integer cycle decoder are
not verified by this program.
