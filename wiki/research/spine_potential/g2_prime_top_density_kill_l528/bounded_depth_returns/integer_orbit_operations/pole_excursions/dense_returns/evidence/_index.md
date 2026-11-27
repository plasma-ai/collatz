---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence
title: "Replay dense-pole closure and normalization controls"
desc: "Complete carry certificate, periodic full depths and exact finite normalization and countercontrol checks."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# Replay dense-pole closure and normalization controls

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/main.py
```

The entry point uses exact integer and rational arithmetic and the shared
Checker. Every obligation remains active under Python optimization; failure
has a nonzero exit code. This is author evidence, not independent verification.

The mathematical input assets/dense_return_certificate.json contains all
4096 residue rows, all 4315 core paths and four escape words. It is a witness
certificate, not a success cache. assets/periodic_words.json contains the
two exact periodic words. The checker rederives their lengths, weights,
whole affine identities, ordinary positive realizers, run bounds, multiplier
bounds and complete periodic depth envelopes. Every complete row and path
is checked; no discovery search is required.

The normalization replay computes r=1..1000 afresh from the integer recurrence
and the specified closing certificate. It checks the exact first-crossing
formula, positive continuation and finite speed inequalities. It also
checks the power-of-two and guarded-unit countercontrols, the h=10 resonant
state over all 1024 words and all prefixes, the short closed return and its
cousin residuals, and the count-only growth inequalities.

Results are regenerated under ignored output/. The full entry point takes
seconds and well under2GiB, and offers no quick mode. Finite speed tests
cannot prove L4624, and no word certificate proves an infinite ordinary
realization. L4623 is a conditional theorem with that open speed premise.
