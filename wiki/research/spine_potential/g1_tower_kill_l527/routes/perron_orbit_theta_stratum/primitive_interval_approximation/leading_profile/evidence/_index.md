---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/evidence
desc: |
  Exact binomial walks, Gaussian values, saturated leading ideals,
  degree-band controls, periodic errors and actual window margins.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T14:44:55Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/leading_profile/evidence/main.py
```

Default and `--quick` perform the same complete finite checks.
Expected runtime is a few seconds. The dependencies are Python
integers, `Fraction`, the repository checker and `python-flint`;
all arithmetic is exact and uses one thread. No saved success
record, external file, lattice search or network request is needed.
A failed check exits nonzero, also under `python -O`.

The inputs are constructed from the explicit binomial crossing
counts on the owning page. The checker verifies:

- the walk lengths, one-counts, strictly positive internal heights
  and binomial downward crossings for m=1,2,3,4;
- their exact Gaussian evaluations for e=0,1,2, with a changed
  crossing pattern as a negative control;
- the leading image ideal's 3-valuation for m=1,2,3 and e=0,1,
  using local Smith elimination, with independent saturated
  integer-kernel calculations on the two smallest windows;
- the endpoint delta=T-1 of the proved degree interval and a
  finite delta=T control where the valuation is smaller;
- the periodic polynomial row's contact, coprimality, height and
  sign, and its exact cleared error for two odd literal continuations;
- denominator cancellation and the preceding-run congruence for
  a rational seed with an initial 3-denominator;
- the depth-25 interior window's exact placement, length rule and
  two conservative positive height margins before the fixed
  seed-height constant.

The local Smith calculation requires a certified nonzero pivot for
every row. Exhausting its modular precision is an error; a separate
negative control checks that refusal. The HNF calculation verifies
its unimodular transformation and the full kernel rank before
computing the ideal.

The large window is checked through the proved formulas, without
constructing its matrix. These finite checks do not prove the
universal degree-band result, cofinal irrationality or a selector
for arbitrary words. The owning page gives the first two arguments
and leaves uniform selection open. This is author evidence,
without independent review.
