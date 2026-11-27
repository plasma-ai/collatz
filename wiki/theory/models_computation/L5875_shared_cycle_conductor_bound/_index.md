---
name: theory/models_computation/L5875_shared_cycle_conductor_bound
title: "L5875 \u2014 a uniform bound for shared cycle conductors"
desc: "Full conductors of shorter positive words in the integer-feasible count strip share less than 2^(279n/500)."
tags: []
sources: []
id: L5875
statement: |
  Let n>n'>=1 and k,k'>=1 satisfy
  3^k<2^n<=4^k and 3^k'<2^n'<=4^k'. Put
  D=2^n-3^k, D'=2^n'-3^k', and d=gcd(D,D'). Then
  d<2^(alpha*n)<2^(279*n/500), where alpha=log(4)/log(12).
  Equivalently the latter bound is the exact inequality d^500<2^(279*n).
  This is a statement about count pairs, not an integer-cycle selector.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# L5875 — a uniform bound for shared cycle conductors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5875_shared_cycle_conductor_bound/_proof|_proof]]: Full conductors of shorter positive words in the integer-feasible count strip share less than 2^(279n/500).

***

The bound limits how much arithmetic can be transported through a shared conductor. It does not make shared factors necessary for a cycle-specific operation.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or formal verification is asserted. The
[[theory/models_computation/L5875_shared_cycle_conductor_bound/_proof|proof gives the complete argument and its scope]].

**Evidence.** The shared
[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/_index|exact checks reconstruct the witnesses and test the stated finite obligations]].
Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py
~~~

## Roadmap

The stated result is complete at author standing. It supplies no universal
integer-cycle selector. The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|compression sketch identifies the remaining selection obligation]].
