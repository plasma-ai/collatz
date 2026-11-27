---
name: theory/g0_cycles/shifted_gcd/L2730_global_bound
title: "L2730: Global shifted-gcd bound"
desc: "L2730: Global shifted-gcd bound."
tags: []
sources: []
id: L2730
statement: "For every primitive positive rational literal-unit 3x+1 cycle x_i=n_i/q, written with one common reduced positive odd denominator q and odd positive numerators n_i, with min_i x_i>1 and exact exponents e_i=v_2(3n_i+q)>=1, the integer G=gcd_i(n_i+q) satisfies G<=2q."
status: open
depends_on: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-28T03:26:10Z
---

# L2730: Global shifted-gcd bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

***

The quantifier includes every adjacent row and the closing row `2^e_i n_(i+1)=3n_i+q`. Primitive means that the cyclic exponent word is not a proper power. The unit one-cycle is excluded by the minimum condition.

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 gives an equivalent denominator inequality]], with no loss of the common ordinary integers. [[theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_index|L2732 supplies a bound depending on the number of blocks]] and [[theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_index|L2734 treats rotations with a unit local defect]] cover classes, not all cycles.

In the all-phase residue setting of [[theory/g0_cycles/L2180_all_phase_prefix_realization/_index|L2180]], a cycle with q<M and n_i+q divisible by 2M has G>=2M>2q. Thus the proposed bound would exclude exactly that comparison class. The further assertion that every hypothetical ordinary nontrivial cycle enters this class or has a residual moment certificate remains open. No whole-cycle-conjecture conclusion is asserted.

**Standing.** Open; no proof or counterexample is supplied.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[theory/g0_cycles/shifted_gcd/L2775_finite_return_components/_index|Exact finite-component exclusion]]
leaves external excursions open. Inside the mixed return family,
[[theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion/_index|the qualified two-run exclusion]]
and [[theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_index|the elementary paired-block exclusion]]
close two unbounded classes without supplying coverage of all words.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated proposition remains open. [[theory/g0_cycles/shifted_gcd/L2753_integer_cell_decomposition/_index|The exact cell decomposition includes the ordinary odd-exponent integer-cycle cell]]. [[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_index|Complete partial pair exclusions]] do not cover all levels, and [[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|mixed-return nondivisibility]] is a tested arithmetic subproblem whose proof would exclude one return family only. The crossing-free ordinary height obligation remains separate.
