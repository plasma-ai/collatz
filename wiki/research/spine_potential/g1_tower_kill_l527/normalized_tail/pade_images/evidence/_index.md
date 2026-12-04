---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence
desc: |
  Reconstruct exact source and image modules, verify retained escape
  witnesses, and reproduce the scalar height failures and transport controls.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence/main.py
```

The checker uses Python integers and exact python-flint rational and
integer matrices. It reconstructs the saturated integer cancellation
kernel by HNF, verifies its unimodular transformation and every
cancellation equation, and forms the unsaturated joint image with
all denominators, scalar content and precision alignment retained.
The retained four-integer certificates in assets/witnesses.json are
exact inputs from those image reductions. They are checked by rational
solution in the reconstructed integral HNF basis, nonzero pair
determinant, complete norm, and two congruences at the same bank.
They need not equal a particular LLL implementation's returned row.

The default checks all five base witnesses, eight defect witnesses,
five integral exact-sequence comparisons, the n=30 and n=40 Smith
arithmetic, 48 monic normality/covariance cases, 64 defect transport
controls, and all scalar, freed-coefficient, sparse-product and
interpolation height grids displayed on the owner pages. A direct
defected-series sum independently checks the functional substitution;
the undeformed bank uses backward Horner evaluation with exact odd
division. Controls retain both signs, c=3,5, the rational 3x-1 cyclic
root and a repeated affine root.

The full run takes roughly a minute and less than 4 GiB in the tested
environment. The exact timing is not a mathematical assertion. With
`--quick`, the checker retains all controls, the first base witness,
the last late-defect witness and the first exact sequence. It omits
the other witnesses, the arithmetic at n=40 and the height grids.
All checks use tools.Checker and remain active under `python -O`.

No cached success output is an input. HNF and LLL transforms are
checked exactly; the reduction proves neither shortestness nor an
asymptotic bound. The universal statements of L3294-L3296 rest on
their written proofs. This evidence is author evidence, not independent
review, and supplies no positive integer realization or proof of L527.

`assets/README.md` and `util/README.md` describe the files in those
folders.
