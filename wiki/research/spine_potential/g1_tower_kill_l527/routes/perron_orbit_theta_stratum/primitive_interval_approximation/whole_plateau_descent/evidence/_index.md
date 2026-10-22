---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/evidence
title: Whole-plateau descent controls
desc: |
  Exact weighted divisions on binary contacts, literal integer
  forms on compatible finite seeds, and full-module conductor
  controls at whole-plateau scales. No uniform selector is tested.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T06:50:02Z
---

# Whole-plateau descent controls

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/evidence/main.py
```

The default and `--quick` execute the same fixed inputs and normally
finish in a few seconds. Arithmetic is exact, using integers, rational
numbers and python-flint polynomials and matrices. The only local runtime
dependency is the shared `tools.Checker` and `tools.evidence_parser`
harness. No source evidence, private file, cached output or search result
is consumed. Failed checks remain failures under `python -O`.

The finite coverage is:

- Complete weighted root removal for one-jump binary contacts with
  p in {4,6,8}, d in {6,8,12}, shift and multiplicity in {1,2,3}.
  Each intermediate row is checked for actual integer weights, contact,
  cap, contraction price and terminal evaluated independence.
- Every five-increment binary weight profile for the scaled-monomial
  operation, with an explicit failure of an unscaled shift.
- Four eight-run choice words at depth eight, with finite positive
  integer seeds computed from their literal parity residues. Their
  full integer kernels give exact cleared forms, divisibility and
  real bounds. These finite seeds are not infinite realizers.
- Both full-module conductor families at M in {512,1024,2048,4096},
  d=log_2(M)+6 and r=ceil(7M/d). The checks reconstruct the model
  rows, determinants, caps, coefficient heights, independent leading
  vectors, dimension inputs, evaluated ratios and all-row lower
  bounds exceeding 2^(6M). The positive variant's actual Taylor
  coefficients are checked, including its nonbinary ratio 3/2.

The full affordable-module conclusion follows from the all-row
inequality and the spanning proof on
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/generic_module_control|the
control page]], not from an enumeration of a huge cube. No finite
sample proves affordable selection for all binary words, rational
seed exclusion, or L527. The evidence is author work and confers no
independent verification tier.
