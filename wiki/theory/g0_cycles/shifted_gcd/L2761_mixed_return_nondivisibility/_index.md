---
name: theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility
title: "L2761: Open nondivisibility for the mixed return family"
desc: "L2761: Open nondivisibility for the mixed return family."
tags: []
sources: []
id: "L2761"
statement: "For every m>=1 and every ordered word of integers t_0,...,t_(m-1)>=11, put T=sum t_i, D=2^(T+8m)-3^T, Q_0=1,N_0=0,Q_(j+1)=2^(t_j+8)Q_j and N_(j+1)=3^t_j N_j+2^(t_j+5)Q_j. If D>0, then D does not divide N_m."
status: "open"
depends_on: ["L2760"]
created: 2026-10-27T17:10:00Z
updated: 2026-10-28T03:26:10Z
---

# L2761: Open nondivisibility for the mixed return family

[[theory/g0_cycles/shifted_gcd/_index|..]]

***

The global shifted-gcd bound would imply this statement. Conversely a counterexample here would refute the bound, but a proof here excludes only the displayed family.

By [[theory/g0_cycles/shifted_gcd/L2763_integer_cell_residue_classes/_index|the integer-case identification]], a counterexample here is a nontrivial positive integer cycle with every exponent odd, so L526 also implies this statement. The family lies in the integer cell, which the consumer statement L2744 does not need.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 proves the conditional cycle construction and the complete test for m<=6]]. Single repeated expanding returns have a shifted valuation obstruction, but arbitrary switching uses different affine centers. The concrete next question is to exploit the full closing numerator and the positive denominator jointly, or construct a divisible pair. Extending a seed census does not supply that missing uniform argument.

**Closed subfamilies.** [[theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion/_index|L2777 excludes at most two constant cyclic runs with its published Rhin qualification]].
[[theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_index|L2779 excludes every concatenation of (13,14) and (14,13) by an elementary interval]].
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The remaining boundary-sum gap]] survives
the refuted residue-growth and run-gap product suppliers; no coverage of
all mixed words by the two proved classes is asserted.

**Standing.** Open. No global proof or counterexample is supplied.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The statement remains open. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
