---
name: theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/evidence
desc: |
  Exact powers-of-nine subgroups, prescribed one-runs, rational periodic
  path rates and a literal positive segment check the sparse obstruction.
tags: []
sources: []
created: 2026-10-21T16:02:37Z
updated: 2026-10-21T16:02:37Z
---

# theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/evidence

[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|..]]

[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/evidence/main.py|main.py]]: ...

***

The driver checks the valuation identity for nine's repeated squaring
through exponent eight and enumerates its full subgroup modulo `2^m`
for every m from three through twelve. Three prescribed one-run
patterns check the memory-reset boundaries. All 32 length-five products
of an explicit rational three-state pair are checked by enumerating
their simple internal cycles. The blocks one and nine have exact rates
`16/3` and `17/3`. A full actual positive `110` segment with 64 loop
repetitions increases that prototype's rank from `1106/3` to `1171/3`.
Changing its one slope and requesting a residue outside the subgroup
are negative controls.

From the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/evidence/main.py`.
The driver uses standard-library integer and rational arithmetic and
the shared Checker, with no solver, files written or numerical spectral
estimates. Full and quick scopes coincide; expected runtime is a few
seconds. All exact input matrices and patterns are in `main.py`.

The
[[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_proof|written
proof]] supplies the unbounded parameter, memory and dimension
arguments. These finite author controls supply no independent tier
and no bounded-depth nondivergence conclusion.
