---
name: theory/models_computation/recursive_capture/L5864_packet_trit_lifting
desc: "Agreement with the reverse minimum seven obstructs bounded extra ternary depth at every even packet position."
tags: []
sources: []
id: L5864
statement: |
  Let q,t,s>=1, n=q*8^t-3, n=7 modulo 3^s and n>=s*3^s. No literal inverse word
  from S^(2t)(n) with at most 2t+s divisions by three reaches an integer below
  n, with arbitrary P depth. More strongly, for every balanced native transfer
  B_y, no tail legal at the positive anchor B_y(7) has slope gamma<2^(-a). This
  does not exclude greater extra ternary depth or a later forward packet exit.
status: proved
tier: 0
depends_on: ["L5862", "L5863"]
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5864_packet_trit_lifting

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5864_packet_trit_lifting/_proof|_proof]]: Exact author argument and scope for L5864.

[[theory/models_computation/recursive_capture/L5864_packet_trit_lifting/evidence/_index|evidence/]]: Executable author checks for L5864.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

**Dependency roles.** [[theory/models_computation/recursive_capture/L5862_native_packet_potential/_index|L5862]] supplies the native potential and balanced transfer bound; [[theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/_index|L5863]] supplies the numerical-to-slope reduction at the stated size bound.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5864_packet_trit_lifting/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
