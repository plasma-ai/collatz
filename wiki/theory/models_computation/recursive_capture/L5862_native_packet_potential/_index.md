---
name: theory/models_computation/recursive_capture/L5862_native_packet_potential
desc: "An exact native potential bounds every inverse word through an expanding packet and classifies its balanced cut."
tags: []
sources: []
id: L5862
statement: |
  For native inverse letters P_-(y)=4y+1, U_-(y)=(4y+1)/3 on y=2 modulo 3 and
  V_-(y)=2y/3 on y=0 modulo 3, start at y=2. Put d=2e-3f for inverse binary and
  ternary counts. With y_j=(10*4^j-1)/3, define F(y_j)=7*sqrt(2)*4^j and
  F(y)=3y+1 otherwise. Each allowed edge satisfies F(next)<=2^(Delta d/2)*F(y).
  Thus d>=0; for f=2u, e=3u+a, one has a>=0 and 3y+1<=7*2^a; for f=2u+1,
  e=3u+2+a, one has a>=0 and 3y+1<=10*2^a. Consequently, for every positive
  integer n=q*8^t-3 with q,t>=1, no literal inverse word from S^(2t)(n)=q*9^t-3
  with f<=2t ends below n, and equality occurs exactly for (UV)^t. At f=2t every
  endpoint is B_y(n)=2^a(n+3)-y-1>=2^a(n+2/3)-2/3>=n, and the inverse word is
  (UV)^(t-f_y/2) H_y, where H_y reverses the native first-return path from y to
  2, with even f_y<=2t and a=e_y-3f_y/2. Padding by P is unrestricted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5862_native_packet_potential

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5862_native_packet_potential/_proof|_proof]]: Exact author argument and scope for L5862.

[[theory/models_computation/recursive_capture/L5862_native_packet_potential/evidence/_index|evidence/]]: Executable author checks for L5862.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5862_native_packet_potential/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
