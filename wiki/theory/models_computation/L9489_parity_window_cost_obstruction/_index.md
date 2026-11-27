---
name: theory/models_computation/L9489_parity_window_cost_obstruction
title: "Finite additive parity-window costs cannot pay all unit odd edges"
desc: "Literal contracting predecessors and same-length expanding edges force contradictory one-cycle rates for every finite additive reader of canonical parity windows, even with signed real weights."
tags: []
sources: []
id: L9489
statement: "Use T, A and W as in the definitions below. For odd n>1 let P(n) be the first bitlen(n) parities of the unhalted shortcut trajectory. No finite deterministic readout with real transition and terminal weights, applied to P(n) with its initial 1 removed, defines a cost h satisfying h(n)>=h(A(n)) for every odd unit n>1 with n,A(n) outside W, strictly whenever n=3 modulo 4. Here unit means not divisible by 3; T(n)=n/2 for even n and (3n+1)/2 for odd n; A(n)=oddpart(3n+1); W is the doubling saturation of the odd values on the halted orbit of 31 and of (c*4^t-1)/3, c in {4,10,34,52}, t>=0."
status: proved
tier: 0
lean: Collatz.L9489.claim
depends_on: ["L9487", "L9488"]
created: 2026-10-28T00:00:00Z
updated: 2026-11-10T01:57:08Z
---

# Finite additive parity-window costs cannot pay all unit odd edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9489_parity_window_cost_obstruction/_proof|_proof]]: Every reachable state has at least the initial one-tail rate, while same-length literal expanding edges force the opposite inequality after a finite telescope.

[[theory/models_computation/L9489_parity_window_cost_obstruction/evidence/_index|evidence/]]: Re-runnable exact integer and rational checks, with explicit finite scope and author standing.

***

**Statement.** Use T, A and W as in the definitions below. For odd n>1 let P(n) be the first bitlen(n) parities of the unhalted shortcut trajectory. No finite deterministic readout with real transition and terminal weights, applied to P(n) with its initial 1 removed, defines a cost h satisfying h(n)>=h(A(n)) for every odd unit n>1 with n,A(n) outside W, strictly whenever n=3 modulo 4. Here unit means not divisible by 3; T(n)=n/2 for even n and (3n+1)/2 for odd n; A(n)=oddpart(3n+1); W is the doubling saturation of the odd values on the halted orbit of 31 and of (c*4^t-1)/3, c in {4,10,34,52}, t>=0.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:` field, `Collatz.L9489.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and no independent examination is retained, so the tier stays as recorded. This excludes the stated certificate class and does not settle the Collatz conjecture.

**Dependency role.** [[theory/models_computation/L9487_odd_normalized_cost_census/_index|L9487 supplies the explicit resolved invariant W and its canonical-language controls]]; its bounded readout census is not used as a premise for the arbitrary-state argument. [[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|The Lean proof uses L9488's rendering of W and its guard that an odd value above 4616 whose odd successor exceeds 17 lies outside W]].

The [full argument](_proof.md) states the reduction and its scope. The [evidence page](evidence/_index.md) gives the re-runnable checks and their limitations.

[[research/models_computation/odd_normalized_binary_costs/_index|The related construction explains the affected descent link and the remaining universal gap]].

## Roadmap

The stated obstruction is closed at author standing. Independent examination is absent; construction of a paying comparison outside this class remains open.
