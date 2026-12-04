---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence
desc: |
  Deterministic reconstruction of positive odd lifts, excess-index
  counterexamples, exact source images, support intersections and price controls.
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence/core.py|core.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence/repairs.py|repairs.py]]: ...

***

Run the full finite check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence/main.py
```

The declared dependencies are the repository Python environment and
python-flint. Python integer and rational arithmetic, HNF, SNF and
LLL are exact; floating logarithms only display already checked
integer prices. Every failed obligation raises or produces a nonzero
exit, including under python -O. There is no quick mode or cache.
The full run takes about thirty seconds on an ordinary workstation, within
a 4 GiB memory ceiling. No Lean or source PDF is required.

The checker covers:

- Sixteen retained positive points: six value-image points, seven
  literal Abel points, two nonliteral bank-eight controls and one
  actual seed 27 point. It reconstructs their odd rational coefficient
  lifts through the full integral contact kernel and checks every
  contact coefficient, both integral evaluations, signs, residual
  precision, original shift and odd evaluated content.
- Six exact value-image equalities at their stated finite cuts,
  without claiming a universal index formula.
- Both literal excess-index counterexamples with explicit growing
  extensions, fixed-image filtration at four precisions, twenty
  additional two-primary images, and negative rational ceilings.
- The literal odd Abel index, seed-seven root space, sign and multiplier
  roots, and the critical whole-coefficient covering obstruction.
- Three exact contact quotients, two aligned intersections with charged
  pullback, support pairing, a finite scalar-shift rank comparison,
  three phase-product prices and four binary-truncation prices.

The retained inputs are exact mathematical witnesses, discovered by
finite lattice reduction and literal-prefix search. Their discovery
history is unnecessary: `source_lifts.json` records image points and
their source parameters, and `literal_images.json` records complete
prefixes and the claimed invariants to be reconstructed. The helper
`core.py` performs the source and lattice checks; `repairs.py` performs
the structural tests. Neither helper writes files. All required inputs
resolve relative to this directory.

The author run passes every declared check, including under python -O.
This records executable coverage, not independent proof verification. The written infinite arguments of
L3320 and L3321 do not follow from the finite table. No cofinal positive
price bound, H1 selector, or Collatz conclusion is certified here.

`assets/README.md` describes the files in `assets/`.
