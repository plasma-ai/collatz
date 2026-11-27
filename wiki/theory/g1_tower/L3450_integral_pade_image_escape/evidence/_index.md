---
name: theory/g1_tower/L3450_integral_pade_image_escape/evidence
desc: Complete integral-image certificates, source-bit flows, odd-index and cyclic controls.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3450_integral_pade_image_escape/evidence

[[theory/g1_tower/L3450_integral_pade_image_escape/_index|..]]

[[theory/g1_tower/L3450_integral_pade_image_escape/evidence/main.py|main.py]]: ...

***

The full entry point reconstructs four binary images at
(D,L,J)=(80,157,0),(160,317,0),(160,289,16),(320,577,32),
four literal/irregular shallow-burst images at (80,153,0),(160,309,0),
and the nonword rational control at (80,145,8). Every integral basis
preimage, contact equation, evaluation, positive witness and escaping
residue is checked. Full constraint rank and primitive integer-kernel
content certify that each two-dimensional image is complete. The two
Gauss branches certify the exact mod-three minimum.

The complete image precision and complete coefficient/evaluation contents
are recomputed. The eight calibration images equal the corresponding
source congruence lattice at their stated precision; no universal odd-unit
claim follows. The source-bit recursion separately reproduces the four
binary and two irregular minima, and retains the rational-bank control.
The degree-eight prime-seven example is checked together with all six
tolls of its positive integer finite realizer. Prime-pattern examples,
the independent closed shallow-burst support formula, and all three
cyclic bank roots are also checked.

The implementation uses exact Python integers/fractions and python-flint.
Small complete-kernel inputs live in assets/. Large polynomial lifts are
reconstructed into ignored output/ and are not cached evidence. All inputs
resolve from an ordinary clone. Finite successful lifts establish no
all-order height estimate, no H1 selector and no new positive integer orbit.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3450_integral_pade_image_escape/evidence/main.py
```

The full replay takes seconds to a few minutes depending on hardware.
`--quick` omits the degree-320 image, both degree-160 burst images and the
long source-bit flows. The default is the complete declared grid.
Every failed obligation exits nonzero, including under `python -O`.
This is author evidence; the all-order minimum theorem has a written proof.
