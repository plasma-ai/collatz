---
name: theory/models_computation/recursive_capture/L5858_symbolic_run_decoder
desc: "A unique symbolic count decoder compiles an unbounded odd run with a finite fallback and an explicit inner rank."
tags: []
sources: []
id: L5858
statement: |
  In the coordinate w=x+1 let o(w)=3w/2, u(w)=(3w+1)/4 and p(w)=(w+1)/4 act
  chronologically. Put a=#o+#u and b=#o+2#u+2#p. For every fixed word B starting
  with u or p, and each reduced paying count pair (a,b)=(k+alpha,k+beta) for
  h(-2)=(p o^k B)(-2), k>=1, there is an effective finite cutoff and at most one
  eventual template C o^(k+s) D. A unique symbolic decoder constructs this
  template or proves its absence, with at most beta-alpha+1 non-o decisions; the
  ordinary fixed-count decoder handles all smaller k. Reduced means not
  beginning ou; paying means 2b_h-3a_h<2b_f-3a_f. Taking the finite count range
  b_B+2<=beta<=b_B+5, a_B+1<=alpha<=beta is complete for this query. The
  statement is restricted to the shared -3 companion query and supplies no outer
  occurrence or termination theorem.
status: proved
tier: 0
depends_on: ["L5843", "L5853"]
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5858_symbolic_run_decoder

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/_proof|_proof]]: Exact author argument and scope for L5858.

[[theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/evidence/_index|evidence/]]: Executable author checks for L5858.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

**Dependency roles.** [[theory/models_computation/L5843_affine_count_decoder/_index|L5843]] supplies the exact fixed-count decoder; [[theory/models_computation/recursive_capture/L5853_all_run_head_compiler/_index|L5853]] supplies the reduced count bound and monomial finishing obstruction.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
