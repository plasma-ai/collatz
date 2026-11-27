---
name: theory/g1_tower/L3452_nonbank_shortest_dual/evidence
desc: Exact saturated dual lattices, nonbank rank witnesses, shortestness and a control phase bound.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3452_nonbank_shortest_dual/evidence

[[theory/g1_tower/L3452_nonbank_shortest_dual/_index|..]]

[[theory/g1_tower/L3452_nonbank_shortest_dual/evidence/main.py|main.py]]: ...

***

The full entry point checks the three windows named on the claim. Assets
contain the actual homogeneous integer kernel rows and target, the integral
dual transforms, two evaluation columns and saturated bank-subspace basis.
Large redundant rational dual coordinates are reconstructed. No saved
success banner, claimed floating norm or LLL shortestness flag is trusted.

The replay checks full rational kernel rank, all contact equations and
ambient integer primitivity. It checks the unimodular dual transforms,
reconstructs exact dual Gram matrices and Schur-complement lower bounds,
and certifies the saturated rank-two bank subspace by Hermite form.
Gauss inequalities certify its shortest vector; exact strict norm
comparisons and a rank-three witness prove the nonbank conclusion. The
second binary and control examples attain the full dual lower bound.
The control phase yields its l1 lower bound by exact rational arithmetic.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3452_nonbank_shortest_dual/evidence/main.py
```

Python integers/fractions and python-flint are the only computational
dependencies beyond the shared Checker. The full replay takes seconds to
a few minutes depending on hardware. Every failed obligation exits nonzero,
including under `python -O`. There is no reduced mode or asymptotic claim.
This is author evidence, not independent review.
