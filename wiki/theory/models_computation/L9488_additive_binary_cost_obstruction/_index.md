---
name: theory/models_computation/L9488_additive_binary_cost_obstruction
title: "Finite additive binary costs cannot pay all unit odd edges"
desc: "A fixed-denominator reset followed by arbitrarily long expansion excludes every finite nonnegative rational additive binary readout on odd parts outside an explicit sparse resolved invariant."
tags: []
sources: []
id: L9488
statement: "Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted at 1, and A(m)=oddpart(3m+1). Let W be the doubling saturation of the odd values on the halted orbit of 31 together with (c*4^t-1)/3 for c in {4,10,34,52}, t>=0. No finite deterministic additive readout with nonnegative rational transition and terminal weights, reading the canonical LSB-first binary word of odd m with its initial 1 removed, has h(m)>=h(A(m)) for every odd m>1 with 3 not dividing m and both endpoints outside W, strictly whenever m=3 modulo 4."
status: proved
tier: 0
lean: Collatz.L9488.claim
depends_on: ["L9487"]
created: 2026-10-28T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# Finite additive binary costs cannot pay all unit odd edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9488_additive_binary_cost_obstruction/_proof|_proof]]: Uniform finite-word bounds, balanced rational tails, correlated arithmetic progressions and literal expanding blocks yield the arbitrary-state obstruction.

[[theory/models_computation/L9488_additive_binary_cost_obstruction/evidence/_index|evidence/]]: Re-runnable exact integer and rational checks, with explicit finite scope and author standing.

***

**Statement.** Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted at 1, and A(m)=oddpart(3m+1). Let W be the doubling saturation of the odd values on the halted orbit of 31 together with (c*4^t-1)/3 for c in {4,10,34,52}, t>=0. No finite deterministic additive readout with nonnegative rational transition and terminal weights, reading the canonical LSB-first binary word of odd m with its initial 1 removed, has h(m)>=h(A(m)) for every odd m>1 with 3 not dividing m and both endpoints outside W, strictly whenever m=3 modulo 4.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field, `Collatz.L9488.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and no independent examination is retained, so the tier stays as recorded. This excludes the stated certificate class and does not settle the Collatz conjecture.

**Dependency role.** [[theory/models_computation/L9487_odd_normalized_cost_census/_index|L9487 supplies the explicit resolved invariant W and its canonical-language controls]]; its bounded readout census is not used as a premise for the arbitrary-state argument.

The [full argument](_proof.md) states the reduction and its scope. The [evidence page](evidence/_index.md) gives the re-runnable checks and their limitations.

[[research/models_computation/odd_normalized_binary_costs/_index|The related construction explains the affected descent link and the remaining universal gap]].

## Roadmap

The stated obstruction is closed at author standing. Independent examination is absent; construction of a paying comparison outside this class remains open.
