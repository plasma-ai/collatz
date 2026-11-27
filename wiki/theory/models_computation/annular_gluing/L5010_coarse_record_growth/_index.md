---
name: theory/models_computation/annular_gluing/L5010_coarse_record_growth
title: "Coarse record growth at a shifted endpoint"
desc: "The sufficient bound mu_T-mu_0<=10T/7 fails at an exact positive integer even though endpoint rank descent succeeds there."
tags: []
sources: []
id: L5010
statement: "For every positive odd integer m>1 with X_8(m)>0, use c=8 and the finite valuation horizons of L5007. Put n_t=S^t m, A_t=sum_(i<t) v2(3n_i+1), lambda_8(n)=10 Lambda_8(n), mu_t=19t-10A_t+lambda_8(n_t), and T=1+J_8(Sm). Then mu_T-mu_0<=10T/7."
status: refuted
tier: 0
depends_on: [L5007]
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T13:28:19Z
---

# Coarse record growth at a shifted endpoint

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5010_coarse_record_growth/_refutation|_refutation]]: The endpoint gain is 539 in a 270-step window, exceeding both the proposed coarse rate and the exact worst-state margin.

[[theory/models_computation/annular_gluing/L5010_coarse_record_growth/evidence/_index|evidence/]]: Re-runnable finite checks for L5010, delegated to the self-contained finite-horizon implementation.

***

## Statement and standing

The asserted universal bound, using
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's fixed integer horizons]],
is false. The exact witness is \(m=52832768957887423\), \(c=8\).
Its [author-recorded refutation](_refutation.md) has tier 0.

Here the scaled anchored maximum is

\[
\mu_t=19t-10A_t+10\Lambda_8(S^t m),\qquad T=1+J_8(Sm).
\]

This inequality would be sufficient for the endpoint rank decrease,
by the strict margin in L5007. Its failure does not refute the endpoint
inequality or Collatz. In fact the endpoint rank decreases at this witness.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5010_coarse_record_growth/evidence/main.py
```

This regenerates the finite prefix and both local maxima using exact
integers. A nonzero exit reports a failed obligation.

## Roadmap

The displayed universal bound is refuted. The
[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|finite-core repair]]
uses a different explicit margin while retaining the same horizon, but
is also refuted by L5142. The distinct endpoint-rank assertion remains
outside these two rate obstructions.
