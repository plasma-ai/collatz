---
name: theory/g0_cycles/L2782_terminal_four_maximum_descent
desc: "A literal return dictionary lowers the maximum on terminal-four words and contextual pairs."
tags: []
sources: []
id: L2782
statement: |
  Put P=(1,2), E=(2), G_r=P^r(1,1,4) for r>=0, and W_r=P^r E for r>=1.
  If one primitive traversal of a nontrivial positive ordinary odd Collatz
  cycle is a cyclic concatenation of E, G_s, and W_r G_s blocks, its
  boundary map H(x)=(7x+2)/9 and the dictionary in the proof produce an
  entire nontrivial positive ordinary integer target cycle with unchanged
  presented counts, primitive odd period no greater than the original,
  and strictly smaller maximum. On concatenations of E and G_s alone,
  M_target <= (7 M_source+2)/9. The target need not belong to this grammar.
status: proved
tier: 0
depends_on: [L2781]
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2782_terminal_four_maximum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2782_terminal_four_maximum_descent/_proof|_proof]]: Return identities, all-phase peak comparisons, and the original maximum rank.

***

This excludes the stated grammar from a globally least cycle under the
rank (primitive odd period, maximum). It does not exclude every cycle in
the grammar by iterating a map whose target may leave it.

**Dependency role.**
[[theory/g0_cycles/L2781_denominator_six_literal_transport/_index|L2781 supplies full integer and literal closure]]
after the return identities are checked.

**Standing.** Author-recorded proof, tier 0. Read [_proof.md](_proof.md).
The [[research/g0_cycles/nonaffine_words/evidence/_index|shared exact evidence]]
checks the formulas, all prefix comparisons on the stated finite grid,
and actual changed-forcing source and target orbits.

## Roadmap

The stated dictionary is complete at author standing. Coverage of an
arbitrary least source remains open in the
[[research/g0_cycles/nonaffine_words/_index|ordinary descent sketch]].
