---
name: theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips
desc: "At a fixed suffix, two sufficiently long coupled runs cannot pay in the shared companion query."
tags: []
sources: []
id: L5861
statement: |
  Use chronological affine letters in w=x+1 as in L5853. For each fixed word B
  starting with u or p, there are effective nonnegative integers K_B,L_B such
  that any reduced head h with h(-2)=(p o^k u o^l B)(-2) and
  2b_h-3a_h<2b_f-3a_f, k,l>=1, has k<=K_B or l<=L_B. This excludes only paying
  shared-companion heads at a fixed suffix; changing companions, actual ternary
  conditions, or an unboundedly varying suffix are outside the assertion.
status: proved
tier: 0
depends_on: ["L5853", "L5857"]
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips/_proof|_proof]]: Exact author argument and scope for L5861.

[[theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips/evidence/_index|evidence/]]: Executable author checks for L5861.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

**Dependency roles.** [[theory/models_computation/recursive_capture/L5853_all_run_head_compiler/_index|L5853]] supplies the reduced count bound and monomial finishing obstruction; [[theory/models_computation/recursive_capture/L5857_separated_run_no_gain/_index|L5857]] supplies the separated replacement no-gain inequality.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
