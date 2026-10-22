---
name: theory/g2_divergence/L790_unit_skip_wall_identity/evidence
desc: |
  Direct determinant checks of the universal four-row identity and legal
  finite-ring branches, with an even nonzero pivot witness and explicit
  refusal of uncovered first-pair parity windows.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L790_unit_skip_wall_identity/evidence

[[theory/g2_divergence/L790_unit_skip_wall_identity/_index|..]]

[[theory/g2_divergence/L790_unit_skip_wall_identity/evidence/main.py|main.py]]: ...

***

The entry point is `main.py`, run from the repository root with
`uv run --no-sync python`. Default and quick modes have the same finite
scope. It uses the standard library and the repository checker, writes
no files, and takes a few seconds.

The first controls evaluate row 8 at columns 64 and 76 for both signs
before a larger scan. Subsequent controls check all 512 binary length-nine
inputs at rows 2 and 3 (1024 cells), 12 explicit signed-integer streams
at rows 2,...,12 and columns 16,...,39 (3168 cells), then the two target
streams at rows 2,...,16 and columns 64,...,95 (960 cells).

Every cell checks the integer polynomial identity. Ring checks use only
reduced inputs and invert only an odd denominator, at the precisions
stated in the driver. Uncovered cells must raise instead of attempting
a quotient. Direct pivoted Bareiss determinants construct the controls;
their divisions are checked exact integer divisions, not ring inversions.

The retained nonunit witness is the plus anchor at (m,n)=(4,66): the
ordinary pivot is 2, the skip numerator is -5, its denominator is -1,
and the determinant is 5. At row 8, column 76 both branches fail their
unit conditions for both signs. These are missing branches of the
constructor, not failures of the polynomial identity.

The proof supplies universal validity. These finite controls confer no
independent tier and establish no complete ring-frame algorithm or floor.
