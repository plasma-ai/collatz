---
name: models_computation/L494_cf_spectral_family/evidence
desc: |
  Machine evidence for L494: CF digits against a known prefix plus
  an independent best-approximation sweep, Beatty blocks, char
  polys by two independent routes (Bareiss interpolation vs
  Faddeev-LeVerrier), Sturm isolation of the largest root,
  primitivity with a minimality guard, strict hi < R envelope
  comparisons, the exact norm identity behind R, E-monotonicity,
  m-independence of the shared slope, and a letter-swap mutation
  leg. Exact arithmetic; quick ~0.3 s, full ~33 s.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L494_cf_spectral_family/evidence

[[models_computation/L494_cf_spectral_family/_index|..]]

[[models_computation/L494_cf_spectral_family/evidence/main.py|main.py]]: Eight
exact legs per CF convergent p/q of log_m 2 (m in {3, 5}) and height E: family
selection two independent ways, the Beatty block build, characteristic
polynomials by Bareiss and Faddeev-LeVerrier (must be identical), Sturm
isolation of the largest real root, the certified primitivity exponent, the
strict envelope hi < R(p, q) with the norm identity, E-monotonicity, and
slope-only dependence with a teeth guard. Integer/Fraction only; ~0.3 s quick,
~33 s full.

[[models_computation/L494_cf_spectral_family/evidence/verify/_index|verify/]]:
Second-route check for L494, preserved from the fresh-context adversarial
verification round: independent CF digits, best approximations by exact
multiplicative distance, characteristic polynomials by Berkowitz (a third
route), own Sturm chains and primitivity certificates at every cell, envelope
spot-verified beyond the grid, both shed-convention readings, next convergents
53/84 and 28/65, and squarefreeness of every chi. Exit 0 = every boolean check
in the preserved output true.

***

One entry point, `main.py`, eight legs A-H per rig (m = 3 and
m = 5): family selection two ways, Beatty block data, char polys by
two independent routes, Sturm isolation, primitivity with the
minimality guard, the envelope and its exact norm identity,
E-monotonicity of lower endpoints, and slope-only dependence with a
non-rotation letter-swap teeth guard. Quick mode runs the same legs
at heights {8, 10} on the convergents with q <= 8; full mode runs
the statement's heights {16, 20} on the full convergent lists
(q <= 65 for m = 3, q <= 7 for m = 5). The claim-local exact linear
algebra (Bareiss determinants, Faddeev-LeVerrier, Sturm chains,
primitivity powers) lives in `util/algebra.py`.
