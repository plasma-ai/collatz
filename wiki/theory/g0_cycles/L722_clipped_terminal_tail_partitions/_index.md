---
name: theory/g0_cycles/L722_clipped_terminal_tail_partitions
desc: |
  A final-valuation tail grammar has matching greedy lower bounds and clipped upper families; h50 attains 96 objects and 4516 parameters.
tags: []
sources: []
id: L722
statement: |
  For the fixed L369 numerical cell and safe PINCH complements
  X_h, h in {50,54,55}, assume complete pointwise DIP/BUDGET
  certifiability by 3000 odd-to-odd blocks. In the terminal-tail grammar
  of _proof.md, an orbit object fixes n-1 exact letters p and a final
  threshold a_n>=e, with modulus exponent at least sum(p)+e and a
  uniform strict test at the synthetic word (p,e). At the first legal
  pointwise depth n_*(x), let e_*(x) be the least passing synthetic
  threshold and b_tail(x)=c_(n_*(x)-1)(x)+e_*(x). The maximum-threshold
  greedy rule gives representatives J. Complete disjoint clipped
  families covering X_h have minimum orbit-object count |J|,
  minimum exact-prefix-letter count sum_(x in J)(n_*(x)-1), and
  minimum total valuation parameters sum_(x in J)n_*(x), counting one
  terminal threshold per object. One family attains all three minima.
  The retained h50 family covers all 332 candidates with zero residual
  and attains 96 objects, 4420 exact-prefix letters and 4516 total
  parameters. All counts exclude the fixed PINCH part. No h54 or
  h55 tail construction is supplied. [map: odd-to-odd shortcut T]
status: proved
tier: 0
depends_on: [L369]
created: 2026-09-13T08:08:00Z
updated: 2026-10-07T20:45:39Z
---

# theory/g0_cycles/L722_clipped_terminal_tail_partitions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/_proof|_proof]]: Author proof of L722, with explicit definitions and premise scope.

[[theory/g0_cycles/L722_clipped_terminal_tail_partitions/evidence/_index|evidence/]]: Default evidence entry for L722, forwarding to the retained complete checker and exact witnesses.

***

**Standing.** Author-recorded proof, tier 0. No independent whole-statement examination or new tier is supplied. On 2026-10-07 the statement's opening was corrected from "For the same fixed L369 numerical cell" to "For the fixed L369 numerical cell": "same" had no antecedent on this card, and the cell is the one fixed in the proof's "Fixed finite domain and certificate predicates" section; no mathematical change.

A final threshold permits several actual terminal valuations in one
object. This is a separate grammar from an exact forced word. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/terminal_tails/_index|h50 tail construction and its remaining scaling question]]
retain the actual 332-member product. Only h50 has a retained construction.
The finite constants and certificate predicates consume
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 at tier 0 (author-recorded)]]. The elementary graph, persistence and
trimming arguments are proved locally; L721's numerical conclusion is not
a premise. No Haar law is consumed.

The pointwise certifiability hypothesis is satisfied on these retained
domains: with the fixed floor and PINCH predicate, X_50 and X_54 are subsets
of X_55, and the [[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|complete h55 input record supplies DIP/BUDGET witnesses for every member]]
at depth at most 177, below 3000. The general statement keeps the hypothesis
explicit; the retained finite inputs discharge it.

This supplies the pointwise premise, without supplying a numerical
h54 or h55 terminal-tail construction.

The [proof](_proof.md) fixes the definitions and implication scope.

## Evidence

The complete h50 checker validates every support and all 332 actual members, recomputes the incompatible basis, and runs six fault controls. The proof covers the conditional h50/h54/h55 theorem; the executable supplies only the h50 construction.

Run the default complete check from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L722_clipped_terminal_tail_partitions/evidence/main.py
```

## Roadmap

The stated scoped conclusion is proved as recorded. Its method and remaining research questions are linked above; those questions are outside this proposition.
