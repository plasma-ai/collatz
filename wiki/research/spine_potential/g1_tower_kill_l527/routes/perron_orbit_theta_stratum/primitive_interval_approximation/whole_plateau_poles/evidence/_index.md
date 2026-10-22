---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/evidence
desc: |
  Exact finite reconstruction of short-contact witnesses, negative-pole
  sign certificates, coprimality, inverse-row normalization, and the
  Hankel determinant identity with proper and improper numerators.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T05:14:21Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/evidence/main.py
```

The default and `--quick` modes both check degrees
$h\in\{4,6,8,12,16,24,32,48,64,96,128\}$. Expected runtime is a few
seconds. Integer and rational arithmetic from `python-flint` checks
the literal word $(10)^{(h-2)/2}0\,1^{h-1}0$, the formulas of
[[theory/g1_tower/L858_short_binary_contact_small_poles/_index|L858]],
and a separate rational reconstruction from those coefficients.
The checks cover all contact coefficients, the next ratio, coprimality,
and the exact signs $Q(-1/4)<0<Q(0)$. No approximate root is used.

The same inputs check the inverse-row quantity in the
[proof sketch](../proof_sketch.md). Both the proper model and the
other one-bit continuation check
[[theory/g1_tower/L857_binary_contact_pole_product/_index|L857's determinant propagation]],
including the numerator transient. The literal degree-four pair pins
the indexing; a changed numerator fails contact, and multiplying both
polynomials by a bad linear factor fails coprimality.

All inputs and checker code are in `main.py`. Its runtime dependencies
are the Python standard library, `python-flint` from the repository's
locked environment, and the shared `tools` checker/parser API. There
are no private imports, external packet files, downloaded assets, or
cached success inputs. Checks remain active under `python -O`.

This is finite author evidence. The infinite family and determinant
theorem rest on their written proofs. These instances do not prove or
refute WP, and a successful run supplies no independent verification
tier.
