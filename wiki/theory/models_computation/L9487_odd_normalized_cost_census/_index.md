---
name: theory/models_computation/L9487_odd_normalized_cost_census
title: "Small odd-normalized binary cost machines cannot pay the complement"
desc: |
  Exact enumeration excludes nonnegative additive binary readouts with
  at most five normalized states, or four on unit sources, for a fixed
  explicitly resolved saturated invariant. The arbitrary-state additive obstruction is recorded separately in L9488.
tags: []
sources: []
id: L9487
statement: |
  Let W be the doubling saturation of the odd values on the finite halted
  shortcut orbit of 31 together with (c*4^t-1)/3 for c in {4,10,34,52}
  and integers t>=0. For odd m let A(m)=oddpart(3m+1). A normalized
  k-state binary additive readout reads the canonical least-significant-first
  word of m with its initial 1 removed, accumulating nonnegative rational
  transition costs and a nonnegative rational terminal-state cost.
  No such readout h with k<=5 satisfies h(m)>=h(A(m)) for every odd
  m>1 with m,A(m) outside W, strictly when m=3 modulo 4. Even when
  the obligation is restricted to m not divisible by 3, no such readout
  with k<=4 exists. The state bounds count reachable normalized states.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:31:56Z
---

# Small odd-normalized binary cost machines cannot pay the complement

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9487_odd_normalized_cost_census/_proof|_proof]]: Explicit resolved invariant languages, canonical table enumeration,
and nonnegative rational Farkas contradictions for actual odd edges.

[[theory/models_computation/L9487_odd_normalized_cost_census/evidence/_index|evidence/]]: Rebuild invariant languages, weighted carry products and all small
normalized readout tables; replay exact rational contradictions.

***

The proof is a complete finite reduction and exact arithmetic census of
the stated bounded classes. It is author-recorded, tier 0; no independent
review, formal verification, or exclusion of arbitrary state counts is
claimed. The full [evidence entry point](evidence/main.py) rebuilds the
finite inequalities and verifies an exact contradiction for every table.

The
[[research/models_computation/odd_normalized_binary_costs/_index|conditional cost construction]]
explains why the missing readout would give all-edge descent, and why this
finite failure does not refute that general construction or convergence.
The source restriction in the second assertion is essential: it is a
separate relaxed instance, not inferred from the first assertion.

## Roadmap

The stated bounded census is closed at author standing. It does not by
itself exclude arbitrary finite machines; the separate argument
[[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|L9488]]
does so for the same normalized additive binary class. A changed
[[research/models_computation/base_six_costs/_index|base-six construction]]
remains open. Independent examination and formal verification are absent.
