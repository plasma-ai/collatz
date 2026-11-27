---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence
title: Exact paid-section identities and polynomial certificates
desc: |
  Whole-cylinder integer polynomial certificates, uniform section checks and original-source price controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:52:48Z
---

# Exact paid-section identities and polynomial certificates

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence/produce.py|produce.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence/main.py
```

It uses Python integers, exact fractions and SymPy integer/symbolic arithmetic
from the repository environment. Expected runtime is a few seconds on one
core. The default check is complete for the declared finite domains; no
reduced quick mode is provided. The126 top-level obligations and their
internal exact checks also pass under Python optimization. Failures return
a nonzero exit. This is author evidence, not independent review or Lean.

- `assets/quadratic_sections.json` contains sixteen integer polynomial
  rows: two basis targets at every r=3,...,10. The checker recomputes
  the word, cylinder, positions and targets, then expands every coefficient
  in the four zero evaluations and the final constant output. The proof
  in L10254 explains why these finite identities cover each entire cylinder.
  A deliberately changed coefficient is rejected as a negative control.
- `assets/calibration.json` retains sixteen original integer coefficient
  rows: four first-return lifts, five extended-support lifts, and seven
  selected four-zero rows. Every raw output, full gcd, price and declared
  primitive precision/quality is recomputed from its actual original source.
  It also retains the exact400-block word for the rational short-arc control.
- `util/uniform_sections.py` checks the all-direction base identities as
  polynomial identities,1768 actual growing-level cases with r=3,...,15,
  and nine full original-direction lifts. L10253's algebraic pullback,
  rather than these finite cases, proves the result for arbitrary r.
- `util/selection_probes.py` reconstructs513 complete finite evaluated
  images, the fixed-direction price relation, ceiling and support-price
  examples,160 local block controls, and exact formal drift/tail controls.
  Its bounded lattice reductions are constructions, not global minima.

The input polynomial rows were constructed by saturated integer-kernel
elimination with exact lattice reduction between equations. Their discovery
is unnecessary for replay. Optional `produce.py --max-level 10` reconstructs
candidate rows and writes only to ignored `output/`; `util/polynomial_sections.py`
is its helper. Larger requested ranges are new computations, not assertions
of the current finite theorem. The checker validates the retained assets
independently of this discovery solver.

Reusable exact prefix and lattice helpers are imported by repository-relative
paths from the parent unweighted-exit and return-stack evidence owners.
Every input resolves relative to the script. Disposable JSON and terminal
transcripts stay under ignored `output/`, and no cached success is accepted.
The retained exact word and rows are inputs, not success summaries.

The finite-to-infinite bridges, scope limits and remaining mathematical
obligations are in [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_proof|the uniform pullback proof]],
[[theory/g2_divergence/L10254_eight_level_complete_evaluated_images/_proof|the polynomial-image proof]],
[[theory/g2_divergence/L10255_bounded_scalar_quadratic_price/_proof|the all-preimage price bound]], and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/selection_controls|the scoped controls]].
