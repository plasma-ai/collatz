---
name: theory/g0_cycles/L2558_finite_return_root_graph
desc: "Fixed-length positive return roots have an exact maximum and native root refinement has finitely many states."
tags: []
sources: []
id: L2558
statement: |
  Fix odd m>=3, nonzero integer b, and d>=1. For positive exponent words
  u of length d define z(u)=b*N(u)/(2^sum(u)-m^d). Among z(u)>0 the maximum
  is attained at u=(a-d+1,1,...,1), where a=ceil(log_2(m^d)) for b>0 and
  a=floor(log_2(m^d)) for b<0. Its numerator is
  m^(d-1)+2^(a-d+1)*(m^(d-1)-2^(d-1))/(m-2). Projection of these roots
  to either adjacent positive odd numerator point on grids of denominator
  g dividing a fixed positive odd q yields a finite graph inside (0,H_d+2].
  This bounds the refinement graph, not complete ordinary orbits. For odd
  integer b>0, a positive odd-rational seed whose actual d-word has a positive
  root cannot project back to itself on a divisor of its reduced denominator
  unless it actually returns after d steps.
status: proved
tier: 0
lean: Collatz.L2558.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L2558_finite_return_root_graph

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2558_finite_return_root_graph/_proof|_proof]]: Fixed-length positive return roots have an exact maximum and native root refinement has finitely many states.

***

**Standing.** Author-recorded proof, tier 0, in [[theory/g0_cycles/L2558_finite_return_root_graph/_proof|the complete scoped argument]]. The declaration named in the `lean:` field, `Collatz.L2558.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the tier stays as recorded. No independent verification is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py` for the exact witnesses and finite controls. Universal implications rest on the written proof.

## Roadmap

The stated claim is complete at author standing. The [[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|source-refinement sketch]] still lacks a changed nontrivial ordinary target of lower original rank; this result does not supply it.
