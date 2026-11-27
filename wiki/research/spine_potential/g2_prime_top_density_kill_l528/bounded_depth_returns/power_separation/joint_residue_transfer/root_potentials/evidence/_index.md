---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence
title: "Exact checks for ordinary-root potentials"
desc: "Reconstructs finite rational countercertificates, the 64-bit prefix search, CRT escapes and finite envelope tests, without a solver or scratch dependencies."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:42:12Z
---

# Exact checks for ordinary-root potentials

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence/main.py
```

The default run is the full declared computation. `main.py` uses the shared
Checker; its explicit internal guards also run under `python -O`. All
arithmetic is integer or rational. The 64-bit tree is complete; the larger
root list is only a list of individual witnesses. The finite growth tests
are not evidence for a universal height bound beyond their declared inputs.

The assets retain the exact rational digit-obstruction supports, two-plane
coefficients and feature constraints, and the thirty ordinary root inputs.
The first failed two-plane power is independently reconstructed and counted;
the other large feature rows are checked as retained finite constraints.
The original nonpower integers are read from the terminal-bank assets,
and the periodic constructor reuses the retained literal-guard checker.
All paths are resolved from these files, not from an uncommitted workspace.

The universal finite-register, envelope, subcritical-excess and two-run
arguments are on L4761, L4762, L4763 and L4765. L4764 remains open.
The evidence reports fresh results under ignored `output/`; no success
cache is read as a premise.
