---
name: theory/models_computation/L9497_binary_block_integer_exclusion
title: "Positive-integer exclusion for two expanding parity blocks"
desc: "A concrete expanding two-block language is an unresolved necessary test for universal payment."
tags: []
sources: []
id: "L9497"
statement: "No positive ordinary integer has an infinite halted-shortcut 3n+1 parity word that is a concatenation of 1101110 and 1110110, with 1 denoting an odd input. This exclusion is called GE_bin."
status: "open"
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Positive-integer exclusion for two expanding parity blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9497_binary_block_integer_exclusion/reduction|reduction]]: Finite positive cylinders and periodic exclusions do not settle an aperiodic infinite ordinary source.

***

**Statement.** No positive ordinary integer has an infinite halted-shortcut 3n+1 parity word that is a concatenation of 1101110 and 1110110, with 1 denoting an odd input. This exclusion is called GE_bin.

**Standing.** Open. No proof or counterexample to this exclusion is held.

The [exact reduction](reduction.md) distinguishes finite positive lifts, eventually periodic exclusions and the unresolved aperiodic infinite case. Universal natural-valued unit payment would exclude the language by five odd drops per block; no such payment is assumed.

[[theory/models_computation/L9498_paired_block_valuation_resets/_index|L9498]] explains why adding the two single-block valuation ranks does not pay switches.

## Roadmap

The exclusion of an aperiodic infinite tape of one positive integer remains open.

[The coupled register construction](../../../research/models_computation/base_six_costs/registers.md) explains which payment and cone obligations remain toward convergence.
