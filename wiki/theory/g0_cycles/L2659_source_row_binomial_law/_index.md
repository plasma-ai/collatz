---
name: theory/g0_cycles/L2659_source_row_binomial_law
desc: "Exact source-row prime-power admission and classification of direct-binomial word images."
tags: []
sources: []
id: L2659
statement: |
  Let a primitive positive odd integer cycle satisfy m*x_i+b=2^e_i*x_(i+1),
  with positive integer letters e_i, positive odd m and odd b. Fix a nonzero
  cyclic shift sigma whose prefix-window sums take exactly w and w+g, g>0.
  For each integer 0<t<g set v_i=e_i-(t/g)*(e_i-e_(i-sigma)). The unique
  closed rational target is the strict convex state interpolation displayed
  in the proof, and it is integral if and only if
  (2^g-1)/(2^gcd(g,t)-1) divides every x_i-x_(i-sigma). If integral, its
  literal states are positive odd integers with strictly smaller maximum.
  This holds for every gcd of the original counts. Every direct binomial
  word image in the full coefficient algebra is a rotation or arises from
  a two-valued window and an integer t in the displayed formula. A source
  with letters in {1,2} has only rotations among its positive direct
  binomial word images. For ordinary sources with A<2K, an integral
  interior interpolation is nonfixed and lowers original primitive rank.
status: proved
tier: 0
depends_on: ["L2646"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:38:58Z
---

# theory/g0_cycles/L2659_source_row_binomial_law

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2659_source_row_binomial_law/_proof|_proof]]: Full prime-power source-state admission, strict convex descent and the complete direct-binomial classification.

***

**Standing.** Author-recorded mathematics by Plasma AI, tier 0. No independent
review or Lean warrant is claimed. The complete argument is in [_proof.md](_proof.md).

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames the ordinary-cycle descent problem]].

**Dependency roles.** [[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|L2646 supplies the full coefficient-algebra transport interface without projecting away modes]].

The [[research/g0_cycles/trace_integrality/source_selection/_index|source-selection argument]]
states the unresolved ordinary-source implication and the controls.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_selection/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_selection/evidence/_index|evidence contract]]
separates finite computations from the unbounded written arguments.

## Roadmap

The stated results are complete at author standing. Universal ordinary-source
selection remains open in the linked research.
