---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/evidence
desc: |
  Exact full-prefix and valuation controls, an expensive Bezout family,
  a polynomial-determinant scope control, and the actual plateau degree
  inequalities. The universal exclusion is proved on the owning page.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T20:16:59Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/evidence/main.py
```

Default and `--quick` have identical finite
coverage and take a few seconds. The driver uses exact rational
polynomials, one python-flint thread, and the shared Checker; its
failure checks remain active under `python -O`.

The twenty-four determinant-one controls have a complete prefix
integral at 2, a specified rational pole and an explicit normalized
Bezout matrix. The driver reconstructs their least clearing factor,
actual integral norm, high residual and exact valuation losses.
They are not binary words. Twelve polynomial-determinant controls
show why the inverse-price argument does not extend when the
determinant vanishes at that pole. They also fail binary positivity.

The degree-eight binary control is retained exactly in the driver,
including its twenty-one coefficients. It passes a long first half
and the first correction, then fails both complete-prefix variants.
The actual plateau inequalities are checked for 6<=n<=64 with
integer arithmetic. These are controls of the derivations; the
universal pole theorem and asymptotic price exclusion have their
proof on the [owning page](../_index.md). No finite census or saved
success output is used as an infinite or cofinal premise.
