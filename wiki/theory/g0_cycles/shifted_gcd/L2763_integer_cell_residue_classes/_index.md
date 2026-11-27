---
name: theory/g0_cycles/shifted_gcd/L2763_integer_cell_residue_classes
title: "L2763: The integer case of the shifted-gcd bound as residue-class cycles"
desc: "L2763: The integer case of the shifted-gcd bound as residue-class cycles."
tags: []
sources: []
id: "L2763"
statement: "For every positive integer 3x+1 cycle in odd form n_i (common denominator q=1), G=gcd_i(n_i+1) is congruent to 2 modulo 4. Hence the q=1 case of L2730 is equivalent to: for every odd prime p, no positive integer 3x+1 cycle of minimum greater than one has all of its odd elements congruent to -1 modulo p. Every such cycle has all exponents congruent to 1 modulo the order of 2 modulo p; for p=3 the condition is exactly that every exponent is odd. Consequently L526 implies the q=1 case of L2730; every ordinary closing sequence of L2760, that is every counterexample to L2761, is a nontrivial positive integer 3x+1 cycle with all exponents odd and so would also refute L526; and the consumer statement L2744 contains no q=1 case."
status: "proved"
depends_on: ["L2760"]
tier: 0
created: 2026-10-27T17:44:00Z
updated: 2026-10-27T17:44:00Z
---

# L2763: The integer case of the shifted-gcd bound as residue-class cycles

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2763_integer_cell_residue_classes/_proof|_proof]]: Author-recorded argument for L2763.

***

The q=1 part of the bound is therefore a family of special cases of the cycle conjecture itself, the case p=3 being cycles with every exponent odd. The consumer needs only q>1. Work in the cell (2,1), including the mixed returns, attacks this family of special cases and not the consumer's cells.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2730_global_bound/_index|L2730 is the bound whose integer case is identified]]; [[theory/g0_cycles/shifted_gcd/L2744_consumer_exclusion/_index|L2744 is the consumer whose domain is checked]]; [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies the integer cycle built from a divisible mixed word]]; [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 is the cycle statement that implies the integer case]]. Only implications are proved; no part of L526 or L2730 is settled.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] records why the integer cell lies off the consumer's path.
