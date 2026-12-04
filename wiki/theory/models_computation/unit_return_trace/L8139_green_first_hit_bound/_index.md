---
name: theory/models_computation/unit_return_trace/L8139_green_first_hit_bound
title: "An exponential Green bound controls first-hit times"
desc: "Fix a positive odd integer y and 0<beta<R=6/3^(log_2(3)). If G_beta(y)=sum_(k>=0) beta^(-k)h_k(y) is finite, then every positive odd first-hit source n reaching y in k odd steps satisfies k <= (log_2(3)/log(R/beta))*log n + O_(y,beta)(log log(n+3)) as n tends to infinity through those sources."
id: "L8139"
statement: "Fix a positive odd integer y and 0<beta<R=6/3^(log_2(3)). If G_beta(y)=sum_(k>=0) beta^(-k)h_k(y) is finite, then every positive odd first-hit source n reaching y in k odd steps satisfies k <= (log_2(3)/log(R/beta))*log n + O_(y,beta)(log log(n+3)) as n tends to infinity through those sources."
status: "proved"
depends_on: ["L8129"]
tier: 0
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# An exponential Green bound controls first-hit times

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8139_green_first_hit_bound/_proof|_proof]]: Argument, exact scope, and limitations for the stated claim.

***

Fix a positive odd integer y and 0<beta<R=6/3^(log_2(3)). If G_beta(y)=sum_(k>=0) beta^(-k)h_k(y) is finite, then every positive odd first-hit source n reaching y in k odd steps satisfies k <= (log_2(3)/log(R/beta))*log n + O_(y,beta)(log log(n+3)) as n tends to infinity through those sources.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129 identifies each actual word with a nonnegative term of G_beta]]. This is a conditional uniform bound, not a finite stopping-time observation. It supplies no proof that G_beta is finite.

## Evidence and standing

Author-recorded tier 0; no independent review or Lean proof is asserted.

[_proof.md](_proof.md) gives the argument.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated proof or refutation is complete at author level. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
