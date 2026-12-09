---
name: theory/models_computation/L10895_finite_binary_recurrence_height
title: "Uniform height of a minimum binary recurrence"
desc: "A primitive convolution lattice and binary shift volume bound the full recurrence height uniformly in degree."
tags: []
sources: []
id: L10895
statement: |
  Let b_0,...,b_(B-1) belong to {0,1}. A forward recurrence is a
  nonzero F with sum_(i=0)^h F_i b_(j+i)=0 for 0<=j<B-h, h=deg F.
  Let F in Z[X] be primitive with positive leading coefficient and of minimum
  possible degree over Q. If h>=1 and B>=2h, put M=B-h+1 and m=B-2h+1.
  Then Mahler(F)<=M^(h/(2m)) and ||F||_1<=2^h M^(h/(2m)). No monicity,
  fixed-degree, fixed-switch or cyclotomic hypothesis is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# Uniform height of a minimum binary recurrence

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10895_finite_binary_recurrence_height/_proof|_proof]]: A primitive convolution lattice and binary shift volume bound the full recurrence height uniformly in degree.

***

**Statement.** Let b_0,...,b_(B-1) belong to {0,1}. A forward recurrence is a nonzero F with sum_(i=0)^h F_i b_(j+i)=0 for 0<=j<B-h, h=deg F. Let F in Z[X] be primitive with positive leading coefficient and of minimum possible degree over Q. If h>=1 and B>=2h, put M=B-h+1 and m=B-2h+1. Then Mahler(F)<=M^(h/(2m)) and ||F||_1<=2^h M^(h/(2m)). No monicity, fixed-degree, fixed-switch or cyclotomic hypothesis is made.

The [proof](_proof.md) bounds every denominator-cleared coefficient. [[theory/models_computation/L10896_paid_low_recurrence_source_bound/_index|The paid source consumer]] uses this full height.

**Scope.** This bounded-word theorem supplies no universal low-complexity condition on an integer orbit.

**Verification.** Author-recorded, tier 0; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

The stated uniform primitive binary-recurrence height bound is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a low-complexity or high-complexity condition on actual integer orbits beyond [[theory/models_computation/L10896_paid_low_recurrence_source_bound/_index|L10896]] (proved, tier 0) remains unresolved.
