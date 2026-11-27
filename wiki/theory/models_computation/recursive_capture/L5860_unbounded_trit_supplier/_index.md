---
name: theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier
desc: "Literal contracting inverse cylinders occur inside every reverse-minimum cylinder and extend to unchanged delayed originals."
tags: []
sources: []
id: L5860
statement: |
  For every E>=3 there is a literal inverse word G_E V^s, with at most 7E
  letters and 6E divisions by three, whose guard is one cylinder n=a_E modulo
  3^(E+s), contained in n=7 modulo 3^E, and whose endpoint is an integer 0<=m<n
  for every positive guarded n. Here G_E is obtained from 7 by E inverse
  divisions, inserting P before residue one, and choosing U at residue zero or V
  at residue two; s>=1 is the least integer with 2^(e+s)<3^(E+s). Each cylinder
  contains n=8^(2^h)-3 for an explicit progression h=1 modulo 16384. From
  reference 207, E>=5 and a final slope below 1/2 similarly give guarded
  captures below the unchanged earlier original N=(64x-45)/81, where x=8^r
  q-3=207 modulo 243, r,q>=1. These are families of original integers, not
  coverage of a preassigned original.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier/_proof|_proof]]: Exact author argument and scope for L5860.

[[theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier/evidence/_index|evidence/]]: Executable author checks for L5860.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5860_unbounded_trit_supplier/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
