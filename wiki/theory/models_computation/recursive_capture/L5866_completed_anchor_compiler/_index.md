---
name: theory/models_computation/recursive_capture/L5866_completed_anchor_compiler
desc: "A completed positive anchor and a finite native classification compile all strict-slope tails without a depth cutoff."
tags: []
sources: []
id: L5866
statement: |
  Fix a positive integer v and completed S paths to zero for every owner
  0<=m<=v+1, with union maximum M. Every balanced transfer B_y(v)=2^a(v+3)-y-1>0
  admitting a literal tail of total normalized slope below one satisfies
  2^a(3v+2)<=3M+2 and 3y+1<=7*2^a. If native first-return membership for this
  finite candidate set is supplied, listing every occurrence of B_y(v) in the
  completed owner paths and reversing its prefix yields every such tail. At
  fixed packet length t the membership test is finite; a uniform all-t catalogue
  requires those native classifications explicitly and must report unresolved
  ones. Each retained occurrence gives a guarded affine endpoint
  m(n)=(2^(a+e)n+C)/3^f with C=3^f*m(v)-2^(a+e)*v, guard n=-C*2^(-(a+e)) modulo
  3^f, and acceptance n>max(0,C/(3^f-2^(a+e))), together with the packet guard
  and transfer-length condition. Use under strong induction requires all
  completed owners already justified, for example v+1<n. No productive-anchor
  existence or outer rank is asserted.
status: proved
tier: 0
depends_on: ["L5862"]
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5866_completed_anchor_compiler

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5866_completed_anchor_compiler/_proof|_proof]]: Exact author argument and scope for L5866.

[[theory/models_computation/recursive_capture/L5866_completed_anchor_compiler/evidence/_index|evidence/]]: Executable author checks for L5866.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

**Dependency roles.** [[theory/models_computation/recursive_capture/L5862_native_packet_potential/_index|L5862]] supplies the native potential and balanced transfer bound.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5866_completed_anchor_compiler/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
