---
name: theory/models_computation/L5824_negative_reserve_minima
desc: "A negative-shadow potential isolates the zero-cost cycle and gives exact inverse minima within a ternary reserve."
tags: []
sources: []
id: L5824
statement: |
  For the guarded inverse maps P(y)=4y+2, U(y)=4y/3 for y=0 mod3,
  and V(y)=(2y-1)/3 for y=2 mod3, let a count U,V, b count two
  for P,U and one for V, and s=2b-3a. At an integer shadow c<=-3,
  v=-(c+1) gives a nonincreasing potential v(2/3)^s. For any fixed
  integer initial c<=-2 other than -1 and fixed upper bound on final s,
  there are finitely many inverse words after removing initial repetitions
  of the -3,-4 cycle; off that cycle there are finitely many words outright.
  Let F_K(Y) be the minimum endpoint of all guarded inverse words from
  Y>=0 with at most K U,V letters and unrestricted P depth. If 3^K divides
  Y+3, then F_K(Y)=(8/9)^floor(K/2)(Y+3)-3. If 3^K divides Y+4,
  then F_0(Y)=Y and, for K>=1,
  F_K(Y)=(2/3)(8/9)^floor((K-1)/2)(Y+4)-3.
status: proved
tier: 0
lean: Collatz.L5824.claim
depends_on: []
created: 2026-10-27T12:45:00Z
updated: 2026-11-22T20:45:43Z
---

# theory/models_computation/L5824_negative_reserve_minima

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5824_negative_reserve_minima/_proof|_proof]]: A bounded-final-charge argument, a uniform affine-offset bound, and exact minima in both phases of the negative two-cycle.

[[theory/models_computation/L5824_negative_reserve_minima/evidence/_index|evidence/]]: Exact local potential checks and complete inverse-query comparisons for both negative-cycle phases.

***

The only zero-charge negative cycle relevant to bounded final charge is
-3 --U--> -4 --V--> -3. Its repetitions cannot be deleted when evaluating
actual packet endpoints: they supply a real factor 8/9 per pair.

The [[theory/models_computation/L5827_reserve_boundary_window/_index|boundary-window theorem]]
uses this potential to retain all competitive branches after the reserve is
crossed. The present exact minimum alone does not justify forcing its
attaining word as the prefix of a larger-budget query.

The potential is a local inverse-tree comparison. It asserts no convergence
theorem for the native negative map and no universal smaller-owner capture.

## Standing and evidence

Author-recorded proof, tier 0. The declaration named in the `lean:` field,
`Collatz.L5824.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. Run the retained
exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5824_negative_reserve_minima/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
