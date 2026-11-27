---
name: theory/models_computation/L7706_fixed_window_coboundary_rigidity
title: "Fixed additive digit windows cannot pay Collatz descent"
desc: "Weak descent forces every fixed binary or ternary window weight to be a zero-mean local coboundary."
tags: []
sources: []
id: L7706
statement: "Let b be 2 or 3, k>=1, and W_phi(n) the sum of a real weight phi over all consecutive length-k windows of the canonical base-b word of n. Let U={n>=1:3 does not divide n}. If F=W_phi+B on U, B is uniformly bounded, and F(n)>=F(T(n)) for every n in U greater than one under the halted shortcut 3x+1 map, then phi(d_1...d_k)=u(d_1...d_(k-1))-u(d_2...d_k) for some real u on length-(k-1) words. Thus F is bounded on U and cannot decrease by a fixed positive amount on every odd edge or on every even edge."
status: proved
tier: 0
lean: Collatz.L7706.claim
depends_on: []
created: 2026-10-27T12:10:11Z
updated: 2026-11-22T20:45:43Z
---

# Fixed additive digit windows cannot pay Collatz descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7706_fixed_window_coboundary_rigidity/_proof|_proof]]: Literal integer cylinders force zero cycle sums, and a finite Fourier calculation gives a local coboundary.

[[theory/models_computation/L7706_fixed_window_coboundary_rigidity/evidence/_index|evidence/]]: Exact modular graph ranks calibrate the fixed-window proof in twelve finite widths.

***

Use canonical words with no leading zeros. A word shorter than \(k\)
contributes zero. Fixed padding changes the sum by a uniformly bounded term,
so it is already covered by \(B\). For \(k=1\), the coboundary is zero.

The [proof](_proof.md) first obtains a constant plus a local coboundary
from an exact multiplication graph, then uses literal parity chains to force
the constant to vanish. It uses no digit-normality or central-limit premise.
The bounded remainder may depend on the whole integer.

**Standing and verification.** Author-recorded proof, tier 0. The
[finite-width evidence](evidence/_index.md) checks the graph equations for
binary widths one through seven and ternary widths one through five. The
written argument supplies the all-width conclusion; the finite ranks do not.
The declaration named in the `lean:` field, `Collatz.L7706.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); it states every part of the claim
and proves it by the multiplication-graph route with an operator argument in
place of the Fourier step. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays at 0.

## Roadmap

The stated additive-window obstruction is closed at author standing.
It does not cover maxima over runs, arbitrary matrix products, or finite
lexicographic tuples of functions. The
[[research/models_computation/automatic_order_compatibility/sequential_ranks|sequential and tropical constructions]]
retain those distinctions and the open all-input construction.
