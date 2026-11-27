---
name: theory/models_computation/recursive_capture/L5853_all_run_head_compiler
desc: "A terminating positive-offset recursion compiles every odd-run length at a fixed suffix, within the specified shared-reserve query."
tags: []
sources: []
id: L5853
statement: |
  Write w=x+1 and use chronological affine letters o(w)=3w/2,
  u(w)=(3w+1)/4, p(w)=(w+1)/4, with counts a=#o+#u and b=#o+2#u+2#p.
  Fix a finite word B beginning with u or p. For every k>=1 put f_k=p o^k B.
  A reduced head is a word h not beginning ou with h(-2)=f_k(-2).
  Call it paying in the shared-reserve query when 2b_h-3a_h<2b_f-3a_f.
  There is an effective terminating procedure returning finitely many small-k
  exceptions and finitely many families C o^(k+s) D, with explicit lower bounds
  on k, whose union is exactly all these paying reduced heads. Initial whole
  ou loops may be removed from the returned families. There is also a finite
  procedure for all reduced monomial finishes C(-2)=-3^t*2^(d-t-2), t>=0,
  at each fixed integer d, under the price test 2b_C-3a_C+t+2d-4<0.
  For d=-1,...,-8 the numbers of finishing families are 1,1,2,0,1,1,0,1.
  For every d>=0 there is no paying monomial finish. These procedures classify
  only the stated companion-return and prescribed shared-reserve cash-out;
  they do not classify all inverse words or prove occurrence on an actual orbit.
status: proved
tier: 0
depends_on: ["L5843"]
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# theory/models_computation/recursive_capture/L5853_all_run_head_compiler

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5853_all_run_head_compiler/_proof|_proof]]: Exact argument and scope for L5853.

[[theory/models_computation/recursive_capture/L5853_all_run_head_compiler/evidence/_index|evidence/]]: Executable author checks for L5853.

***

The [proof](_proof.md) supplies the exact argument. Standing is
author-recorded, tier 0; no independent review or formal verification is claimed.

The decoder supplies finite count queries; positive-offset separation removes the unbounded odd-run parameter. Completeness is restricted to the stated shadow and cash-out architecture.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/_index|recursive construction]] distinguishes this
result from universal capture and outer termination. The
[[theory/models_computation/recursive_capture/L5853_all_run_head_compiler/evidence/_index|executable evidence]] states its exact finite domains.

## Roadmap

The stated result has no remaining author proof gap. The outer capture
construction remains open; this result supplies only the interface stated above.
