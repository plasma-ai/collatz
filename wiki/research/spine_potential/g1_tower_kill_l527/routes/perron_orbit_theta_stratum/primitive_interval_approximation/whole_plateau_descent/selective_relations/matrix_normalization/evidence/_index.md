---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/evidence
title: Binary matrix normalization evidence
desc: |
  Exact parity discrepancies, finite-tail bounds, critical degree
  inequalities and a paid even-denominator partial whose full binary
  prefix fails. The universal arguments remain in the owning page.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T17:50:55Z
---

# Binary matrix normalization evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/evidence/main.py
```

The default and `--quick` cover the same fixed inputs and finish in a
few seconds. All arithmetic is exact, using Python integers and
fractions and one python-flint thread. The runtime dependencies are
the shared `tools.Checker` and `tools.evidence_parser` harness.
Guards remain active under `python -O`; no saved output, private
file or other evidence program is imported.

The check reconstructs the following finite controls:

- 648 integral or odd-normalized determinant-one matrices, with
  p in {12,16,20}, D in {81,243}, x in {8,32}, upper coefficients
  in {-3,0,2} divided by 1 or 3, and lower coefficients in the
  same set divided respectively by 1 or 5. It checks the degree
  hypotheses, shared prefix, discrepancies -x and an odd rational,
  and actual binary failure.
- Six exact geometric models at p in {12,20,28}. Constant models
  fail by a negative coefficient; doubling models stay binary
  through p+1 and then fail by the odd coefficient D.
- Every seven-bit prefix, four denominator polynomials and three
  exact rational evaluation points, for 1536 finite-tail cases.
  The complete convolution checks both the error and ratio bounds.
- The critical-degree exclusion at n=6,...,50, and exact degree,
  evaluation-loss and conductor inequalities at n in {11,12,13,14}.
  Their infinite versions rely on the owning proofs.
- Three primitive paid lower shears at d in {6,8,12}, with integral
  comparison F. Their cleared evaluated denominator has an even
  factor absent from F, so the C=1 divisor screen cannot be reused.
  The same controls fail the binary first coefficient.
- The displayed degree-seven rational model, its twelvefold
  stretch, the normalized Bezout matrix, its primitive clearing
  C=2^18 and actual coefficient norm. It verifies 180 binary
  coefficients of the scalar model, the entire reciprocal-square
  prefix of length 356, its negative first correction, equality
  of the evaluated fractions, and three different Bezout choices
  with the same prefix and evaluation.

All exact inputs are formulas or coefficient lists in `main.py` and
the [owning argument](../_index.md). The program reconstructs them;
it does not rerun an exploratory recurrence search. The parity and
denominator lower bounds, and the conditional full-module conclusion,
are proved in prose. No finite count establishes a universal matrix
construction, the actual binary supplier, or a literal seed exclusion.
All evidence is author work, without independent verification.
