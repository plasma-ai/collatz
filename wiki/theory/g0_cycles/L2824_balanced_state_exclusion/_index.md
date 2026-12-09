---
name: theory/g0_cycles/L2824_balanced_state_exclusion
desc: "The specified balanced state families are excluded as ordinary sources by factor complexity and integer spacing, conditional on an explicit logarithmic estimate."
tags: []
sources: []
id: L2824
statement: |
  Assume every nontrivial ordinary positive cycle with minimum at
  least 33000 satisfies A ln 2-K ln 3 > exp[-13.3(0.46057+ln K)].
  Then none of the balanced source words specified in L2818 for odd
  prime block counts r>=3, either of the balanced coprime sources of
  L2819 for r=2^j>=8, or the balanced sources of L2820 for odd prime
  r>=3, is an ordinary positive cycle word. For these specified
  families p_w(n)<=(15/2)n+630 and, on any hypothetical ordinary
  member, max/min<2^56. The infinite exclusion starts at actual odd
  period K=4096; all 91 source words below that cutoff are excluded
  by exact repeated-window checks. Arbitrary orders of the same blocks
  and arbitrary ordinary cycles are not covered.
status: proved
tier: 0
depends_on: [L2818, L2819, L2820]
created: 2026-10-28T23:34:10Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2824_balanced_state_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2824_balanced_state_exclusion/_proof|_proof]]: The specified balanced state families are excluded as ordinary sources by factor complexity and integer spacing, conditional on an explicit logarithmic estimate.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The claim is conditional on its displayed logarithmic estimate. Its finite checks and the combinatorial reduction are author-recorded.

The [[theory/g0_cycles/L2824_balanced_state_exclusion/_proof|proof gives the exact reduction and scope]].
The [[research/g0_cycles/nonaffine_words/source_constraints/evidence/_index|shared executable evidence checks its finite inputs and literal controls]].
The [[research/g0_cycles/nonaffine_words/source_constraints/_index|whole-source sketch keeps ordinary coverage open]].

## Roadmap

The stated conditional exclusion of balanced state families is closed at author standing (tier 0; no independent review or Lean formalization). Extending coverage beyond these restricted families in [[research/g0_cycles/nonaffine_words/source_constraints/_index|the whole-source sketch]] remains open.
