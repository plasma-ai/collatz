---
name: theory/g1_tower/L3459_orbit_convolution_identity/evidence
desc: Exact orbit convolution, gap, divisor and Hankel checks, with retained same-bank renewal rows and finite-congruence controls.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3459_orbit_convolution_identity/evidence

[[theory/g1_tower/L3459_orbit_convolution_identity/_index|..]]

[[theory/g1_tower/L3459_orbit_convolution_identity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3459_orbit_convolution_identity/evidence/main.py
```

The driver verifies the positive finite reset realizers, full integral
contact kernels, scalar-index formulas, zero-image gap, signed cone
counterexample, Hankel identities, and fixed-ray precision ceiling. It
also reconstructs the deterministic high-congruence counterexample and
replays every integral renewal row in `assets/direction_renewal.json`.
Each row's contact, exact source precision, complete content, positive
integer root guard and rational paid margin are checked at the one
retained original burst bank.

`util/words.py` constructs odd-step sources directly from finite
trajectories. `util/diagnostics.py` uses the exact-kernel routines in
[[theory/g1_tower/L3453_contact_defect_image_update/evidence/_index|L3453's evidence]] and the retained source inputs in
[[theory/g1_tower/L3456_integral_lift_phase_bound/evidence/_index|L3456's evidence]]. No scratch file or cached successful output is an input.

Arithmetic uses Python integers and fractions and exact `python-flint`
matrices from the project evidence dependencies. Default and `--quick`
run the same finite checks, normally within a
minute. Checks remain enabled under `python -O`; failure returns a
nonzero status. The all-order statements rest on the written proofs.
