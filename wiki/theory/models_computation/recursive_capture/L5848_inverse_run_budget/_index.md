---
name: theory/models_computation/recursive_capture/L5848_inverse_run_budget
desc: "An exact height bound makes inverse capture decidable at a fixed number of odd inverse runs."
tags: []
sources: []
id: L5848
statement: |
  On nonnegative integers define S by o(x)=(3x+1)/2 for odd x,
  u(x)=3x/4 for x=0 mod 4, and p(x)=(x-2)/4 for x=2 mod 4.
  Inverse letters are P(x)=4x+2, U(x)=4x/3 when 3 divides x,
  and V(x)=(2x-1)/3 when x=2 mod 3. Words are chronological;
  affine evaluations outside literal guards use these same formulas.
  For this literal S map, put R(B)=3^floor(log2(B+1))-1
  for B>=0, H_0(n)=n-1 and H_(k+1)(n)=R(H_k(n)), n>0.
  Every guarded inverse path from a nonnegative x to some 0<=m<n
  containing at most k maximal V runs stays at height at most H_k(n).
  The complete query for such a path terminates by the lexicographic
  rank (k,H_k(n)-x), after accepting x<n and rejecting over-height
  states: enumerate P/U moves and all finite V runs, charging one
  unit of budget for each enumerated V run. R(B) is the sharp
  maximum endpoint of one maximal forward o run from m<=B.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5848_inverse_run_budget

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5848_inverse_run_budget/_proof|_proof]]: Exact argument and scope for L5848.

[[theory/models_computation/recursive_capture/L5848_inverse_run_budget/evidence/_index|evidence/]]: Executable author checks for L5848.

***

The [proof](_proof.md) records the exact hypotheses, integer guards
and scope of this result. Standing is author-recorded, tier 0.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5848_inverse_run_budget/evidence/main.py
```

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|The recursive-capture sketch states how this result is used and what remains open]].

## Roadmap

The stated result has no remaining author proof gap. Universal
coverage and outer termination are separate open obligations.
