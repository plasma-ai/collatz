---
name: theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion
desc: "A primitive height-31 positive rational word has full plus-conductor divisibility; its integral difference graph has an odd reversal cycle."
tags: []
sources: []
id: L1083
statement: |
  Let w=(e_0,...,e_(2t-1)) be a positive exponent word of total 2a,
  D=2^a-3^t>0, M=2^a+3^t, E_j=sum_(i<j)e_i, and
  rho(w)=sum_(j<2t)3^(2t-1-j)2^E_j.
  Put h_i=sum_(j<t)e_(i+j)-a, with cyclic indices.
  If |h_i|=H for every i and H>=1, then M does not divide rho(w).
status: refuted
tier: 0
depends_on: []
created: 2026-10-25T02:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_refutation|_refutation]]: An exact odd return at height 31, its positive primitive word, and the failed ordinary integrality of its sum coordinate.

[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence/_index|evidence/]]: Constant-memory exact replay of the height-31 return, its exponent totals and switch threshold, with symbolic reconstruction bounds.

***

The [exact counterexample](_refutation.md) has $H=31$,
$t=11545611$, and $a=23091106$. Its positive word is primitive.
Its normalized differences are ordinary integers, and its difference graph
has a closed walk containing exactly one height-sign reversal. The reversal
returns crossing seed 1 to 1, also refuting uniform strict seed decrease.

The [executable evidence](evidence/_index.md) reconstructs the witness from
one specified integer recurrence, using constant memory. No large word file
or cached computation is required.

**Standing.** Author-recorded, tier 0. This refutes the displayed all-height
plus-conductor exclusion, not
[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|the height range one through twenty]]
or integer cycle exclusion. One source phase lies strictly between 1 and 2,
so the full integer-source hypothesis fails. The sum-coordinate repair
remains open as explained in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences|the coupled-coordinate analysis]].

## Roadmap

The stated refutation is closed at author standing (tier 0; no independent review or Lean formalization). Retaining the coupled sum coordinate to cover all constant and changing heights in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences|the coupled-coordinate analysis]] remains open.
