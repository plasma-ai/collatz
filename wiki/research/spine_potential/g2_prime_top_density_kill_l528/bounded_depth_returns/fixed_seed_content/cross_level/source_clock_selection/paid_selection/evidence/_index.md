---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence
title: Exact evidence for paid signed source selection
desc: |
  Portable fixed-source checks of signed pencils, four-zero and head sections, full Smith lattices, content and actual-clock prices.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for paid signed source selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -B wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/evidence/main.py
```

The default checks all fifteen groups, in under a minute in the prepared
environment. It uses Python integers, exact fractions and the installed
SymPy integer Smith and LLL implementations. Checks explicitly verify the
Smith identities, diagonal form and unimodular matrices; no numerical
rounding certifies the outputs. Failures return nonzero, also with Python
optimization. There is no quick mode with weaker coverage.

Exact required inputs are literal source integers, clocks, supports and
targets in util/. Every execution rebuilds original prefix rows, complete
contents, coefficient rows, prices and first failures. Generated JSON goes
only to ignored output/. Cached output is not an input or a success warrant.
The support matrices and Smith certificates are rebuilt and checked each run.

The checks cover the formulas and witnesses in
[[theory/g2_divergence/L10259_signed_paid_pencil_saturation/_index|L10259]], [[theory/g2_divergence/L10260_two_block_binary_four_zero_sections/_index|L10260]],
[[theory/g2_divergence/L10261_ordinary_head_paid_sections/_index|L10261]] and [[theory/g2_divergence/L10262_ordinary_block_odd_coset_price/_index|L10262]], plus the
failed implications described on the research pages. Universal statements
rest on their written algebra, not on these finite lists. Minimal scalar
means minimum within the specified finite support; all lattice-reduction
prices are verified upper bounds, never certified nearest-point minima.
No infinite-source rate, source exclusion or independent tier is asserted.

The existing source-clock evidence supplies the unchanged original-prefix,
signed and native-quinary arithmetic helpers. Its files resolve from this
repository by path; no private scratch, network, cached archive or external
workspace is required.

`util/README.md` describes the files in `util/`.
