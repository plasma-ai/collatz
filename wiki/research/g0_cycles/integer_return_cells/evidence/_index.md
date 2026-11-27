---
name: research/g0_cycles/integer_return_cells/evidence
desc: "Exact replay of frozen residue/rank separations, full inverse cuts, forcing tails, integer packing, complete masks and ordinary comparison cycles."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# research/g0_cycles/integer_return_cells/evidence

[[research/g0_cycles/integer_return_cells/_index|..]]

[[research/g0_cycles/integer_return_cells/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/integer_return_cells/evidence/main.py
```

The default performs the full retained check; expected runtime is under
a minute. It uses Python integers and rational arithmetic in the
repository environment, with the shared Checker and evidence parser.
No outside source, network, scratch path or saved success output is
an input. It exits nonzero on failure, including with Python `-O`.

`assets/words.json` holds the frozen physical words separating scalar
spacing, exact cells, rank feasibility and simultaneous inverse cuts.
They are witnesses selected by finite exploration; no discovery search
needs replay. `assets/runs.json` holds the exact 136 switched P-run
lengths in the K800 small-core control. The deep one-exit words are
specified by their exact repeated-letter formulas in the driver.

The driver checks:

- The exact packing constants, complete descent identities and packing
  of distinct endpoints from ordinary paths. Rational cycle identities
  do not substitute for the ordinary packing test.
- Both directions of the two-sided cylinder congruences on ordinary
  paths, the complete quotient rows and the four nontrivial comparison
  cycles for 3x-1 and 5x+1.
- Every frozen separating word, all predecessor vectors on successful
  finite-cut tests, the K-step affine operator identity and long raw
  anchor gaps. The solver reports an exhausted update limit as undecided.
- Positive-tail identities outside the canonical rank domain as well as
  the range-9126 witness. Rank checks are restricted to their certified
  coprime small-defect regimes; the tail identity is not.
- Exact joint mask factors at four depths through length 24, brute-force
  short mask counts, rational complete-context reconstruction and phase
  perturbation checks. Logarithms use a rational series with a proved
  geometric remainder. No floating value decides a mathematical check.
- The complete narrow common-affine dictionary enumeration, the fixed
  whole-core obstruction and exposed constants for the restricted W bound.
- Literal rational W first-return guards and full physical-context
  reconstruction, including both boundary runs, plus exact short mask
  enumeration and the local phase factors through length 80.
- The seven canonical K5/A8 number-field norms and all-composition modular
  counts in the algebraic controls, including direct small-case enumeration.

This is author evidence for the linked arguments and finite witnesses.
It supplies neither independent verification nor an exhaustive census of
ordinary cycles. The uniform candidate-residue exclusion is open.
