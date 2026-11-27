---
name: theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer
desc: A nonzero stabilization odometer from an initial state at most the firing thresholds has coordinate gcd one.
tags: []
sources: []
id: L5771
statement: |
  In the cyclic network (Lv)_i=Q_i v_i-m v_(i-1), with integers
  r>=1, m>=1, Q_i>=2 and product(Q_i)>m^r, let c be an integer
  initial state with 0<=c_i<=Q_i. If its stabilization odometer
  v is nonzero, then gcd(v_0,...,v_(r-1))=1.
status: proved
tier: 0
depends_on: [L5770]
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---

# theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer

[[theory/models_computation/cyclic_firings/_index|..]]

[[theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer/_proof|_proof]]: Dividing a hypothetical common factor produces a smaller stable upper script, contradicting least action.

***

**Dependency role.** The least-action argument in
[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770
compares a legal odometer with any stable upper script]].

The [_proof.md](_proof.md) is a short convexity argument. The initial
bound is inclusive: \(c_i=Q_i\) is allowed, although the terminal state
must be strictly below every threshold.

**Standing.** Author-recorded proof, tier 0; no independent review or Lean
warrant. No production-three hypothesis is used.

**Verification.** Check the displayed proof. From the repository root the
shared finite driver also checks the exact schedule-transfer witnesses:

    uv run --no-sync python wiki/research/models_computation/firing_dependencies/evidence/main.py

[[research/models_computation/firing_dependencies/transfers|The gluing
attempt lacks the initial-state transfer needed to use this lemma]].

## Roadmap

The gcd statement is proved. A cycle exclusion would additionally need
a justified transfer of an even remaining odometer to an initial state
at most \(Q\). The recorded transfer is false.
