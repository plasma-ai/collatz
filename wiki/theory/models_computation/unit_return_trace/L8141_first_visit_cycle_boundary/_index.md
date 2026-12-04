---
name: theory/models_computation/unit_return_trace/L8141_first_visit_cycle_boundary
title: "Finite first-visit mass and its cycle-entry boundary"
desc: "For T(n)=oddpart(3n+1), an odd cutoff N>=1 and s>1, kill paths below N and define F_N(y) as the sum of alpha^s over first-visit sources n>=N reaching odd y>=N, where alpha=3^k/2^A and the source y has weight one. Then F_N(y)<=y^s sum_(n>=N,n odd)n^(-s)<infinity. With K(y,p)=(3/2^a)^s for T(p)=y and p>=N, sum_p K(y,p)F_N(p)=F_N(y)-1 for acyclic y, and equals F_N(y)-1+gamma^s J_N(y) on a cycle Gamma, where gamma is its lap slope and J_N(y)=1+sum_(p outside Gamma,T(p)=y,p>=N)K(y,p)F_N(p)."
id: "L8141"
statement: "For T(n)=oddpart(3n+1), an odd cutoff N>=1 and s>1, kill paths below N and define F_N(y) as the sum of alpha^s over first-visit sources n>=N reaching odd y>=N, where alpha=3^k/2^A and the source y has weight one. Then F_N(y)<=y^s sum_(n>=N,n odd)n^(-s)<infinity. With K(y,p)=(3/2^a)^s for T(p)=y and p>=N, sum_p K(y,p)F_N(p)=F_N(y)-1 for acyclic y, and equals F_N(y)-1+gamma^s J_N(y) on a cycle Gamma, where gamma is its lap slope and J_N(y)=1+sum_(p outside Gamma,T(p)=y,p>=N)K(y,p)F_N(p)."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Finite first-visit mass and its cycle-entry boundary

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8141_first_visit_cycle_boundary/_proof|_proof]]: Argument, exact scope, and limitations for the stated claim.

***

For T(n)=oddpart(3n+1), an odd cutoff N>=1 and s>1, kill paths below N and define F_N(y) as the sum of alpha^s over first-visit sources n>=N reaching odd y>=N, where alpha=3^k/2^A and the source y has weight one. Then F_N(y)<=y^s sum_(n>=N,n odd)n^(-s)<infinity. With K(y,p)=(3/2^a)^s for T(p)=y and p>=N, sum_p K(y,p)F_N(p)=F_N(y)-1 for acyclic y, and equals F_N(y)-1+gamma^s J_N(y) on a cycle Gamma, where gamma is its lap slope and J_N(y)=1+sum_(p outside Gamma,T(p)=y,p>=N)K(y,p)F_N(p).

The extra term is positive on every actual cycle and cannot be dropped. [[research/models_computation/unit_return_trace/height_depth/first_visits|The gradient residual, moving-cut failure, and compensated equality case expose the remaining sign problem]].

## Evidence and standing

Author-recorded tier 0; no independent review or Lean proof is asserted.

[_proof.md](_proof.md) gives the argument.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated proof or refutation is complete at author level. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
