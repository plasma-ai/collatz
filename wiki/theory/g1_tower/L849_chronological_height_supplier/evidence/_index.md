---
name: theory/g1_tower/L849_chronological_height_supplier/evidence
desc: |
  Exact rational profile integrals, a mutation of the deficit bound,
  the ordered integer box on a logarithmic-depth prefix, a
  literal-zero signed control and the exact cost of common-root
  division in the chronological weights.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T23:28:11Z
---

# theory/g1_tower/L849_chronological_height_supplier/evidence

[[theory/g1_tower/L849_chronological_height_supplier/_index|..]]

[[theory/g1_tower/L849_chronological_height_supplier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L849_chronological_height_supplier/evidence/main.py
```

Default and `--quick` run the same bounded controls, normally within
a few seconds. The runtime closure consists of `main.py`,
`tools.Checker`, `tools.evidence_parser` and the standard library.
All mathematical arithmetic is exact integer or Fraction arithmetic.
There are no external inputs, discovery dependencies or parallel jobs.
Failures give a nonzero exit status, including under `python -O`.

The driver checks the following finite consequences and boundaries of
[[theory/g1_tower/L849_chronological_height_supplier/_proof|the proof]]:

- Five linear contact profiles, a deficit peak at the column endpoint
  and a pulse after it. Continuous row maxima are integrated as exact
  upper envelopes of affine functions, including their crossing points.
- Twenty-four deterministic piecewise linear deficit profiles with
  varying growth rate and slopes, testing the deficit price away
  from the linear profiles.
- A failed stronger mutation replacing the deficit price ar^2 by ar^2/2.
- The exact box and image cardinalities on 1024 ordered parity letters
  with d_j=floor(log_2(j+1))+6 and choices equal to one plus
  the parity of the number of nonzero binary digits of j. The finite
  box uses explicit rational parameters and checks its height directly;
  it is not an estimate of the asymptotic cutoff in the theorem.
- The periodic signed seed -19/11 for the word (1110)^infinity,
  with a nonzero evaluated contact pair and an affordable weighted
  norm, but an identically zero literal form. Its positive-sign row
  distinguishes signed-rational equality from positive-integer escape.
- Common-root division on an ordered mixed parity word at three
  multiplicities, checking integral weights, the exact triangular
  transform, both contact equations and the binomial weighted price.
- An all-one contact row whose weighted literal size bound increases
  under a single root division, with the exact ratio retained. These
  last two controls test the
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/rectangular_supplier|priced
  escape successor]], not an evaluated escape conclusion of L849.

The finite prefix and all witnesses are reconstructed from formulas
in the driver. No infinite membership or universal existence theorem
is inferred from this finite sample. The proof supplies universality;
evaluated escape and L527 remain open.
