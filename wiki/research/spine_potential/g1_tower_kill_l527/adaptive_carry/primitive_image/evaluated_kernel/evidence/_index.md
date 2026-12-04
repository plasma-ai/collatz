---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/evidence
desc: "Portable exact reconstruction of full images, guarded finite certificates and source controls."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/evidence/main.py

The full run uses the installed repository environment, exact Python
integers and fractions, and python-flint. It reconstructs the complete
integer contact kernels and full projected lattices of all 22 selected
P2, TM and burst inputs. The assets retain only exact image bases and
finite certificates; the large kernel matrices are reconstructed.

The verifier checks 50 global finite maximum-norm minima, 26 odd
lifts back into the original image, full coordinate gcds, 42 exact
original-word valuations, and both local and original roots. It checks
the entire preceding height box, independently of the optimizer.
It also checks 160 image-ideal cases with nonunit evaluations, 40
prime-local divided-difference cases including higher prime powers,
24 random convex local cases, and 20 P2 full-index cases with 40
additional original forms. The random convex cases check only the
two- and three-primary statements, never the P2 odd product.

The adjacent-square calibration checks residual coprimality for
orders 1 through 25. It is a finite observation and is not needed
by the all-order maximal-minor proof.

The synthetic index-pin lattice, six completely grouped cycle images,
three multiplier/sign cycles, the seed-seven zero and the positive
analytic pin model test the source and root restrictions. The
analytic model checks 44 coefficients and six images. All checks use
explicit failures and run under Python -O.

The full run is intended for a few minutes on a current workstation;
the largest integer image reconstructions dominate its time.
Quick mode omits seven image reconstructions above order 24 and
announces the reduction. It still checks the retained finite
certificates, and is not a substitute for full image reconstruction.
Runtime output is disposable and is not read as evidence.

The all-order proofs are the written claim arguments. These are
author checks, not independent mathematical review, and no cofinal
height theorem is tested or inferred. The input families and finite
surplus tables are in [the guarded-height account](../guarded_height.md).

`assets/README.md` describes the files in `assets/`.
