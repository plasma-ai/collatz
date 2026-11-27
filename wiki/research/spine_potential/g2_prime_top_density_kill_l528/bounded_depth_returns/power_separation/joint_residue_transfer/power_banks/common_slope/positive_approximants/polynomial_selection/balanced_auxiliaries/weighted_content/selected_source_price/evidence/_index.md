---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence
title: "Evidence for selected faces and affine source prices"
desc: "Reruns exact analytic certificates, complete primitive bases, guarded original sources and full affine prices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:23:23Z
---

# Evidence for selected faces and affine source prices

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/main.py
```

The default is the full deterministic suite of 559 records in 34 stages.
It uses Python integers, `Fraction`, python-flint, NumPy and SciPy from the
repository environment. Numerical linear programming only proposes a face;
exact rational reconstruction checks its contacts, positivity and full
primitive content before accepting it. Numerical infeasibility is never a
verdict: an exact strict separator is required. Exhaustion or failure to
reconstruct a certificate fails the run.

The stages check five analytic smoothing certificates, 29 growing-order
faces, three complete positive-rounding repairs, six literal face cuts,
117 value-zero normal matrices, 27 word-charge cuts, 37 affine-price cuts,
18 formal and 13 actual primitive-projection cuts, seven extra literal and
nested fixtures, and six border-defect cases. Twelve additional stages reconstruct finite pins, original image indices, the positive-pin counterexample, root peeling and nonzero-defect branches, the all-order witness and automatic repairs, delayed diagonal banks and exact price thresholds. Each stage verifies its exact
case count. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/fixtures|fixture specification]] fixes
all sources, generators, guards and their mathematical roles. The [pin, root and diagonal fixtures](../pin_fixtures.md) specify the additional coverage. No external input, private file or saved success log is needed.

The runtime is several minutes on one CPU, with the broader-support exact
rounding and the final border matrix taking most of the work. Use
`--output-dir PATH` for disposable logs; the default `output/` is ignored.
`--stage NAME` explicitly runs only one named stage and does not claim the
whole suite. All theorem checks use `Checker` and remain active under
`python -O`. A failed exact obligation exits nonzero.

**Scope.** These checks reconstruct finite witnesses and algebraic identities.
The infinite signed-smoothing theorem and conditional consumer implications
also require their written author arguments. No finite run proves a selected
ordinary-source price estimate, any of the three literal exclusions, or L528.
No independent review or tier promotion is claimed.


The additional quotient stages reconstruct the full source-class correction,
all nonzero multiples in the real kernel, real-image lifts, complete residue
cosets, exact phase transport and all 28 joint-image/rank branches. The
price_witnesses stage independently substitutes both printed GE vectors and
the exact trace minima. The endpoint stages check corrected circular arcs,
integer annihilator lengths, the phase recursion and repetition congruences.
The endpoint_fourier stage alone uses exploratory double precision, with
explicit tolerances against exact residue membership; its numbers prove no
asymptotic theorem. The exact absolute floor has a separate written proof.
The [quotient account](../quotient_prices.md) and
[endpoint account](../endpoint_limits.md) state each limitation.
