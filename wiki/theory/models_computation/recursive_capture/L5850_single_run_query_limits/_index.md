---
name: theory/models_computation/recursive_capture/L5850_single_run_query_limits
desc: "A complete single-P-run query has a finite height bound that does not bound an entire capture path."
tags: []
sources: []
id: L5850
statement: |
  On nonnegative integers define S by o(x)=(3x+1)/2 for odd x,
  u(x)=3x/4 for x=0 mod 4, and p(x)=(x-2)/4 for x=2 mod 4.
  Inverse letters are P(x)=4x+2, U(x)=4x/3 when 3 divides x,
  and V(x)=(2x-1)/3 when x=2 mod 3. Words are chronological;
  affine evaluations outside literal guards use these same formulas.
  For fixed n>0 and x>0, existence of a guarded inverse word
  P^s V^t taking x to an integer m<n is decided by enumerating only
  s with P^s(x)+1<(n+1)^2 and, for each, taking t=v3(P^s(x)+1).
  The bound does not constrain an entire co-orbit capture: every
  path in the undirected literal S graph from 13 to an integer below
  13 reaches a value greater than 196. Greedy replacement of the
  current state by its least single-run inverse owner followed by
  a forward step can retrace 3 -> 5 -> 3.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5850_single_run_query_limits

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5850_single_run_query_limits/_proof|_proof]]: Exact argument and scope for L5850.

[[theory/models_computation/recursive_capture/L5850_single_run_query_limits/evidence/_index|evidence/]]: Executable author checks for L5850.

***

The [proof](_proof.md) records the exact hypotheses, integer guards
and scope of this result. Standing is author-recorded, tier 0.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5850_single_run_query_limits/evidence/main.py
```

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|The recursive-capture sketch states how this result is used and what remains open]].

## Roadmap

The stated result has no remaining author proof gap. Universal
coverage and outer termination are separate open obligations.
