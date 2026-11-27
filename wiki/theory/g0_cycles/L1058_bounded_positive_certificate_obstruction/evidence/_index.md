---
name: theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/evidence
desc: "Exact author checks of the 13-bit four-sum obstruction, contracting-block family, 54-letter counterexample, and integer controls."
tags: []
sources: []
created: 2026-10-24T12:57:39Z
updated: 2026-10-24T12:57:39Z
---

# theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/evidence

[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_index|..]]

[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/evidence/main.py
```

The checker computes the 13-element residue set modulo 8192 and all 1820
four-sums; verifies the two exact block fixed-point bounds, determinant,
and three-block first-positive-cell comparison; reconstructs all rotations
of the 54-letter witness independently and checks its 395010 four-sums;
and preserves the integer sign and multiplier controls. Inputs are the
explicit block parameters in the statement and proof, embedded in the
entry point. No generated input or external file is required.

These checks take a few seconds and run unchanged under optimized Python.
The proof for arbitrary coefficient mass and arbitrary block count is
mathematical; finite computations do not verify those quantifiers.
The evidence is author-recorded and asserts no independent review or Lean
standing.
