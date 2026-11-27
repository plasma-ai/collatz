---
name: research/g0_cycles/source_context_carries/profile_selection/coupled_tables/seed_selection
desc: "An exact guarded native failure of one divisor seed and two successful alternative seeds."
tags: []
sources: []
created: 2026-10-30T14:20:00Z
updated: 2026-10-30T14:20:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/coupled_tables/seed_selection

The divisor proposal takes q to be the factor of m+c remaining after removing powers of 2 and 3, and tries z=m-2(m+c)/q when q>1. It is not a uniform native return theorem.

The retained exact counterexample has source word (1,1,1,1,1,1,2,2,1,2,2,2,2,2,2,2,2), forcing c=5077565, minimum m=254120003>33c, and q=2024981. The candidate z=254119747 reaches a cycle of minimum 437820623, period17 and total27 after914 transient steps. The entire source and trajectory are retained in evidence/assets/seed_failure.json and checked from the literal recurrence, not from a cached status.

The repair replaces z by m-2k(m+c)/q. At k=2, seed254119491 has4245 transient steps before a cycle of minimum36818371, period136 and total216. At k=4, seed254118979 has8 transient steps before a cycle of minimum225319363, period17 and total27. Both literal paths are retained and checked. These successes refute a blanket obstruction to varying k, but do not supply a uniform choice, a closure bound, or an ordinary nonbase guarantee.

The failure is at the original forcing c, not forcing one. The source word, native denominator and full integer rows are all checked. The ordinary coverage question remains open. The [signed table](construction.md) is a different positive construction on its stated source class; [variable clocks](variable_clocks.md) separately remove a fixed-average restriction.
