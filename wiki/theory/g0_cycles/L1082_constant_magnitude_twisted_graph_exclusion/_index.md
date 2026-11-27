---
name: theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion
desc: "Constant absolute half discrepancy from one through twenty prevents plus-conductor cancellation, uniformly in the word's length."
tags: []
sources: []
id: L1082
statement: |
  Let w=(e_0,...,e_(2t-1)) be a word of positive integers of total 2a,
  with t>=1 and D=2^a-3^t>0. Put M=2^a+3^t,
  E_j=sum_(i<j)e_i, rho(w)=sum_(j<2t)3^(2t-1-j)2^E_j,
  and h_i=sum_(j<t)e_(i+j)-a, with cyclic indices.
  If |h_i|=H for every i and 1<=H<=20, then M does not divide rho(w).
  Consequently no positive integer 3x+1 cycle has such an exponent word.
status: proved
tier: 0
depends_on: [L1069]
created: 2026-10-25T02:03:51Z
updated: 2026-10-25T02:43:02Z
---

# theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_proof|_proof]]: Integral twisted differences, the height-switch threshold, and a finite graph covering all word lengths at each stated height.

[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/evidence/_index|evidence/]]: Complete reachable transition graphs for heights one through twenty, with exact closure and cycle checks and a forcing-59 control.

***

The [proof](_proof.md) reduces every period at a given height to a finite
transition graph of odd integers. Its exact finite closure is checked by
[the executable evidence](evidence/_index.md); this is not a bounded census
of cycle words. Heights 4 and 6 also have short explicit proofs in the graph.

**Dependency role.** [[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069 identifies plus-conductor cancellation with integral normalized differences]].
The argument uses that integrality and positive exponent letters. It needs
neither a shortest cycle nor the sum-coordinate conductor condition.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.
The graph calculation is part of the proof, at exactly the stated height bound.

## Roadmap

The scoped claim has no open proof obligation.
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|The unrestricted all-height plus-conductor extension is false at height 31]].
Full-integer exclusion at arbitrary height and a replacement for changing magnitudes remain open in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|the full integer reconstruction sketch]].
