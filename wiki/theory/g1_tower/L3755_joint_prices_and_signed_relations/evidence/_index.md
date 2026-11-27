---
name: theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence
desc: Exact mixed-product, normalization, full-norm, rank and finite-source certificates for L3755--L3757; numerical Haar fits are a separate optional probe.
tags: []
sources: []
created: 2026-10-28T21:41:17Z
updated: 2026-10-28T21:41:17Z
---

# theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|..]]

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/produce.py|produce.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/main.py`.
It uses the prepared project environment and normally takes a few seconds.
Default and `--quick` have the same coverage. Every failed check raises or
returns nonzero, including with Python optimization enabled. No cached
output is consumed. Inputs are the explicit integers and finite cuts
in the code, plus the fixed source in
`wiki/theory/g1_tower/L3751_deep_return_positive_cost/evidence/assets/source.json`.
Generated JSON goes only to ignored `output/`.

## Exact scope

- For [[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|L3755's signed relation test]],
  integer product counts through degree three retain every old and new row.
  The source27 cubic witness, its minimal joint fibre order and its rational
  small-scale sign certificate are recomputed. Native, signed and quinary
  cycle examples preserve their full graph structure.
- For L3755's concentration test, ten rational sparse convolutions retain
  both norms at cuts8,10 of source41, at degrees0,1,2,8,16. Character
  independence and the exact limiting constants are checked separately.
- For [[theory/g1_tower/L3756_frozen_shifted_limit/_index|L3756's coordinate identities]],
  four fixed sources check the product, additive sum and every finite
  suffix, including terminal states. The exact threshold certificates and
  periodic exclusions are included. The infinite limit and tail bound are
  the proof, not an assertion inferred from finite sources.
  The retained L3751 witness is also iterated to its first repeat at1866,
  with preperiod1864 and period2, to exclude an infinite-tail interpretation.
- For [[theory/g1_tower/L3757_head_rank_and_depth_scope/_index|L3757's rank and depth distinctions]],
  five deep-source examples retain fifteen complete covariance corrections;
  five fixed-prime pre-head examples check exact lifted valuations; five
  rank censuses include the source27 birth without a new prime; nine
  periodic tests retain complete products, and the signed fixed point is
  handled outside the zero-shift character chart.

The analytic controls 1+z+z^2 and1+z+z^3 are explicitly non-orbit
polynomials. The n_D and powers-of-five families vary their source and
cannot stand for one infinite H1 integer orbit. No finite calculation
certifies the published theorems imported by L3757 or the universal
Jensen and subspace arguments.

## Optional numerical exploration

Run `produce.py --case=dependent` or `produce.py --case=independent`
with `uv run --no-sync python` from the repository root, using this
evidence directory's repository-relative path. The first is the
source27 cumulative old-density test with three cycle controls; the
second is the source41 independent-head comparison. Their descriptions
state exact sample counts and fixed seeds. Dependencies include NumPy
and SciPy. Keep their native numerical libraries single-threaded when
running under a shared resource allowance.

These fits have no certified quadrature errors. Sampled centers do not
certify true Haar logarithmic normalization; numerical stationarity
does not certify an H1 estimate. Discrete joint and greedy prices use
the same sampled seed norm; exact-seed-scaled energy is labeled
separately. The research account records rounded observations only.
