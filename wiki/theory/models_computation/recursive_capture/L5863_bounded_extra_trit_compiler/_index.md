---
name: theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler
desc: "A finite normalized query covers all packet inverses at fixed extra ternary depth, with explicit size and native-membership conditions."
tags: []
sources: []
id: L5863
statement: |
  Fix q,t,s>=1 and n=q*8^t-3. Every first capture using at most 2t+s inverse
  divisions at S^(2t)(n) has a balanced transfer B_y(n)=2^a(n+3)-y-1 satisfying
  2^(a+s)<3^s and 3y+1<=7*2^a. For n>=s*3^s, that capture has total normalized
  slope 2^(a+e_tail)/3^f_tail<1. The finite candidate y set is decidable at
  fixed t by following each native path until its first visit to 2, a
  repetition, or more than 2t non-p steps. The finite strict-slope tail query
  includes arbitrary P depth and may keep the least binary exponent at fixed
  (used ternary divisions, remaining residue). It therefore decides numerical
  capture at this budget when n>=s*3^s. At a uniform symbolic t, uncompleted
  native membership queries remain unresolved; below the size bound, slope-only
  absence is not numerical absence.
status: proved
tier: 0
depends_on: ["L5862"]
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/_proof|_proof]]: Exact author argument and scope for L5863.

[[theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/evidence/_index|evidence/]]: Executable author checks for L5863.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

**Dependency roles.** [[theory/models_computation/recursive_capture/L5862_native_packet_potential/_index|L5862]] supplies the native potential and balanced transfer bound.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5863_bounded_extra_trit_compiler/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
