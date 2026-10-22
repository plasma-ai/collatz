---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence
title: Exact relative-width controls
desc: |
  Two retained coprime bad-relative rows, constant-word factor
  removal, parameter price bounds and delayed-prefix controls.
  Finite author checks, with the runtime closure retained.
tags: []
sources: []
created: 2026-10-20T20:00:29Z
updated: 2026-10-20T20:00:29Z
---

# Exact relative-width controls

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/main.py|main.py]]: ...

***

These are author checks by Plasma AI for
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]],
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]
and the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/replacement_attacks|replacement
attacks]]. They confer no independent tier.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/evidence/main.py
```

The run takes a few seconds or less and writes nothing.
Default and `--quick` have identical coverage. Python integers,
`Fraction` and python-flint polynomial arithmetic are exact.
The repository environment is specified by `pyproject.toml`
and `uv.lock`; no additional installation is needed.

## Exact inputs and coverage

The new mathematical input
[assets/coprime_slab_rows.json](assets/coprime_slab_rows.json)
contains a complete 64-bit choice word and two complete
integer pairs, at M=64, L=40, d=10. Each pair is checked
for contact, degree, joint content, polynomial coprimality,
the imposed near-evaluation factor, the explicit height bound,
priced scaling into the normalized integer kernel, nonzero
evaluation, failure of the relative inequality and
its specified quotient sign. Changing the numerator's constant
coefficient is a failing-contact control.

The asset was obtained by imposing
Q=(59049z-8191)^10 S on that one specified word and solving
the resulting integer contact system. Retained coefficients,
not a discovery log or a repeated search, are the evidence.
The finite parameters are not the commissioned relation
M=ceil(16k/d) at k=2^n. Both coprime pairs have degree 40,
so neither tests L750's lower-degree common-function condition.

The other controls are constructed in the checker:

- A constant word with common z, Dz-x and near-evaluation
  factors: the first two cancellations retain failure, whereas
  general gcd removal yields the successful row (1,1-z).
- Integer bounds at n=11,16,20,32 for the actual scales:
  the mask degree, image-count bound and coefficient price.
  These calculations do not allocate or enumerate the windows.
- The two delayed functions with periods (5,6) and (6,7):
  proper reduced degree, exact binary prefix, first failed
  ratio, relative inequality and the fixed-prefix uniqueness
  degree comparison.
- Fixed block substitutions of lengths 2,3,5 into the two
  degree-5 and degree-8 wrong-sign controls, with constant
  and alternating inserted bits. These read only the
  `sign_controls` objects from the existing
  [window witness file](../../evidence/assets/witnesses.json).
  They check the coefficient substitution, the degree after
  cancellation and the exact first forbidden transition.
- The exact inequality 6^3<2^8 used in the asymptotic
  conditional root certificate.
- The exact inequality 27^3 1000^5>251^8 for the weaker
  root bound on a cofinal evaluation band, the actual
  evaluation point at n=300 in that band, and the two
  delayed functions' relative certificates there. No
  n=300 coefficient window is constructed.

Every mathematical predicate uses `Checker`; failure returns
nonzero even under `python -O`. The checker does not test a
universal root theorem or infer one from its two stable examples.
Cofinality of the selected band is proved by irrational rotation
in L750; it is not inferred from the single checked index.

## Runtime input closure

[assets/runtime_closure.json](assets/runtime_closure.json)
names the entry point, retained mathematical input, loaded
repository Python files, external module names and environment
files. Paths are relative to the repository, and the manifest
contains no byte-hash acceptance condition. The entry point
uses the shared `tools.Checker` and `tools.evidence_parser`;
their package initialization imports additional maintained
repository modules listed in the closure.

The unbounded slab and factor-price statements rest on their
written proofs. The finite controls provide reproducible
boundary examples and falsification checks, not a proof of
uniform selection, positive-realizer exclusion or L527.
