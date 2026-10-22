---
name: theory/g2_divergence/L950_surplus_defect_selection/evidence
title: Evidence for the surplus defect quotient and selectors
desc: |
  Complete small quotient controls, fresh literal qualification,
  exact seed reconstruction, complete h=1,2 congruence lattices
  and boundary controls for direct and backward-shift lifts.
tags: []
sources: []
created: 2026-10-21T13:44:56Z
updated: 2026-10-21T13:44:56Z
---

# Evidence for the surplus defect quotient and selectors

[[theory/g2_divergence/L950_surplus_defect_selection/_index|..]]

[[theory/g2_divergence/L950_surplus_defect_selection/evidence/main.py|main.py]]: ...

***

The deterministic [main.py](main.py) uses exact integers, rational
polynomials and F_23, with one FLINT thread. Run from the repository
root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L950_surplus_defect_selection/evidence/main.py
```

The full run takes several minutes and uses less than 2 GiB.
Every failed mathematical obligation returns a nonzero exit, also
under Python optimization. The optional `--quick` runs only small
controls and explicitly omits all literal height conclusions.

The exact inputs are the unchanged public files
`wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/assets/window.json`
and `wiki/theory/g2_divergence/L808_short_sum_zero_image_separation/evidence/assets/parameters.json`.
The former retains all literal signs and channels; the latter retains
the two exact large integer seed parameter pairs. The new witnesses
are the explicit formulas in the owning proof and this driver,
reconstructed from these inputs rather than stored success output.
No private packet is used.

The driver imports arithmetic functions from the unchanged public
L808 `evidence/main.py`, whose only further mathematical runtime
module is L799 `evidence/util/arithmetic.py`. That module supplies
verified polynomial rank certificates, the complete signed scan
and bounded-memory exact convolution. The dependency closure is
standard Python, python-flint, and `tools.Checker/evidence_parser`.
The imported drivers are not executed as scripts. No file is written
and no network or discovery search is needed.

The checked coverage is:

- All 14094 vectors in the declared small cubes for periodic inputs
  at r=2,3 and every 0<=h<r, comparing direct dense kernel
  equations with necessity and sufficiency of the full quotient.
- Positive unit leading coefficients, integer nonsign prefixes and
  nonunit integral transport ratios, exercising the general theorem's
  hypotheses beyond the literal sign application.
- Direct comparison of complete signed scans on all 64 six-letter
  sign words, together with rejection of nonintegral parameters,
  proper sublattices and corrupted original kernel vectors.
- Fresh base qualification, including the actual difference jump,
  both same-prime ranks, the complete signed domain and longest run.
  The complete changed domains at h=1,2,6552 are additional controls.
- The whole rational inverse congruence and the complete L808 seed
  parameter plane, followed by both original integral seed vectors,
  their heights, even b coordinates and nonzero sums modulo 23.
- Every congruence in the three- and four-parameter lattices h=1,2,
  their exact unimodular-intersection index, and every original
  equation of all seven lifted basis vectors.
- Sixteen direct reconstruction controls: both seeds at
  h=0,1,2,15,16,63,64,6552. These include both defect signs and
  both sides of the reciprocal's short-period boundaries.
- Twelve backward reconstruction controls: both seeds at
  (h,t)=(1,1),(2,1),(2,2),(6552,1),(6552,3276),(6552,6552).
  Every original coefficient equation and the full height are checked.
- The entire truncated reciprocal through 6552, its rational identity,
  and the exact uniform constants in both height estimates.

The proofs of L949 and L950 carry the universal algebra and the
whole h interval. The explicit reconstruction controls alone do
not establish those quantifiers. The test runs neither a census
of arbitrary surplus windows nor an unbounded fixed-source theorem.
Author execution confers no independent verification tier.
