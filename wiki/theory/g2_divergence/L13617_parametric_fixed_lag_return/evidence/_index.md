---
name: theory/g2_divergence/L13617_parametric_fixed_lag_return/evidence
desc: |
  Certified 133-bit flint.arb verification of the exact L13583-sharpened
  fixed-lag exponents omega = 10000/19273, tau = 14273/19273,
  omega/(2 kappa), and d_8 omega against the L980 baseline.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13617_parametric_fixed_lag_return/evidence

[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|..]]

[[theory/g2_divergence/L13617_parametric_fixed_lag_return/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs exact `Fraction`
identities and 40-digit (~133-bit) certified `flint.arb` ball arithmetic
to verify:

1. Exact rational identities `omega = 10000/19273`, `tau = 14273/19273`,
   `(1 - omega)/beta = omega`, and `omega/(2 kappa) = 50000/2563309` at
   `beta = 9273/10000`, `kappa = 133/10`.
2. Certified decimal enclosures `omega in (0.51886058216, 0.51886058217)`,
   `tau in (0.74056970891, 0.74056970892)`,
   `omega/(2 kappa) in (0.01950603692, 0.01950603693)`, and
   `d_8 omega in (0.3219085029, 0.3219085030)`.
3. Strict improvement over the `L980` baseline (`beta = H_2(1/alpha)`):
   `beta_new < beta_old`, `tau_new < tau_old`, and
   `omega_new/(2 kappa) > omega_old/(2 kappa)`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13617_parametric_fixed_lag_return/evidence/main.py
```
