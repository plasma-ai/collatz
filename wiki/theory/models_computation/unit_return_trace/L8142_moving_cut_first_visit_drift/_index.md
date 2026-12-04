---
name: theory/models_computation/unit_return_trace/L8142_moving_cut_first_visit_drift
title: "Moving-cut first-visit drift"
desc: "Let s=log_2(3). For a positive odd y, let F_diag(y) sum (3^k/2^A)^s over all positive odd sources n>=y at their first hit of y under T(n)=oddpart(3n+1), without killing intermediate paths; include the zero-step source y. Put g_diag(y)=F_diag(y)/(y+1/3)^s. For every positive odd n>=1025 with T(n)>=1025, g_diag(T(n))>g_diag(n)."
id: "L8142"
statement: "Let s=log_2(3). For a positive odd y, let F_diag(y) sum (3^k/2^A)^s over all positive odd sources n>=y at their first hit of y under T(n)=oddpart(3n+1), without killing intermediate paths; include the zero-step source y. Put g_diag(y)=F_diag(y)/(y+1/3)^s. For every positive odd n>=1025 with T(n)>=1025, g_diag(T(n))>g_diag(n)."
status: "refuted"
depends_on: []
tier: 0
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Moving-cut first-visit drift

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8142_moving_cut_first_visit_drift/_refutation|_refutation]]: Argument, exact scope, and limitations for the stated claim.

***

Let s=log_2(3). For a positive odd y, let F_diag(y) sum (3^k/2^A)^s over all positive odd sources n>=y at their first hit of y under T(n)=oddpart(3n+1), without killing intermediate paths; include the zero-step source y. Put g_diag(y)=F_diag(y)/(y+1/3)^s. For every positive odd n>=1025 with T(n)>=1025, g_diag(T(n))>g_diag(n).

The exact edge 1079->1619 reverses the proposed inequality even after every omitted source is bounded. The fixed common-cut variants are not refuted by this counterexample.

## Evidence and standing

Author-recorded tier 0; no independent review or Lean proof is asserted.

[_refutation.md](_refutation.md) gives the argument.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated proof or refutation is complete at author level. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
