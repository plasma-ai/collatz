---
name: theory/g0_cycles/L2563_positive_endpoint_completion
desc: "Positive-root endpoint completion is finite and every resulting cycle has a bounded actual anchor."
tags: []
sources: []
id: L2563
statement: |
  Fix odd m>=3, positive odd b, odd q>=1 and d>=1. Enlarge the native root-projection graph on positive odd rationals with denominator dividing q by the actual d-step endpoint whenever the actual prefix has positive return root. From finitely many initial seeds this graph is finite. A nonempty closed set consisting only of positive-root nonreturn vertices contains a loop of literal endpoint arrows, which concatenates to an actual cycle. Every endpoint phase of such a loop is at most H_d, the maximum positive d-word return root. An early actual cycle of period r<=d has a phase at most J_d=max_(1<=r<=d) H_r. Consequently, if all positive odd ordinary integers at most J_d reach the ordinary fixed point, this construction supplies no nontrivial ordinary cycle, regardless of the period of an endpoint loop. For m=3,b=1 this premise holds for every d<=17.
status: proved
tier: 0
depends_on: ["L2558"]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2563_positive_endpoint_completion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2563_positive_endpoint_completion/_proof|_proof]]: Positive-root endpoint completion is finite and every resulting cycle has a bounded actual anchor.

***

**Standing.** Author-recorded, tier 0. The [[theory/g0_cycles/L2563_positive_endpoint_completion/_proof|complete scoped argument]] and exact executable evidence support this claim; no independent review or promotion is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py`. The universal implications have written proofs; the finite witnesses and stated ranges are recomputed from exact inputs.

**Role and remaining gap.** The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|source-completion sketch]] still needs a source-conditioned nontrivial ordinary target of lower original primitive rank. This claim does not supply that input.

## Roadmap

The stated positive-endpoint finiteness and anchor bound are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a source-conditioned nontrivial ordinary target of lower original primitive rank in [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|the source-completion sketch]] remains open.
