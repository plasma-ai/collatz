---
name: theory/models_computation/recursive_capture/L5865_companion_changing_capture
desc: "Two guarded packet productions give literal smaller owners while changing the auxiliary companion."
tags: []
sources: []
id: L5865
statement: |
  For every q,t>=1 put n=q*8^t-3 and X=S^(2t)(n)=q*9^t-3. If n=70 modulo 81, the
  literal inverse word (UV)^(t-1) PVV UVVV at X ends at m=(64n-25)/81<n. If n=22
  modulo 729, the word (UV)^(t-1) PVV UUVVVV ends at m=(512n-329)/729<n. Both
  endpoints are nonnegative integers and their forward orbits meet n's orbit at
  X. Every t admits each guard by CRT. The first production has auxiliary fixed
  point -25/17, so these suppliers are not restricted to a common -3 companion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5865_companion_changing_capture

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5865_companion_changing_capture/_proof|_proof]]: Exact author argument and scope for L5865.

[[theory/models_computation/recursive_capture/L5865_companion_changing_capture/evidence/_index|evidence/]]: Executable author checks for L5865.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5865_companion_changing_capture/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
