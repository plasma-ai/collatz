---
name: theory/models_computation/L9723_three_jump_exclusion
title: "L9723: Exclusion of three phase jumps at coprime type"
desc: "An odd norm bound and Rhin's published logarithm estimate exclude ordinary integrality for every admissible three-jump profile."
tags: []
sources: []
id: L9723
statement: "For a positive exponent word of length n>=3 and sum E with gcd(n,E)=1, n<E<2n and D=2^E-3^n>1, put A_j=sum_(i<=j)a_i, r_j=jE mod n and f(r_j)=A_j-floor(jE/n), with A_0=0 and f(r+n)=f(r)+1. If exactly three of the cyclic jumps f(r)-f(r-1), 0<=r<n, are nonzero, then D does not divide the cycle numerator N=sum_(0<=j<n)3^(n-1-j)2^A_j. In particular no ordinary positive cycle of this coprime type has three jumps."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T14:00:00Z
updated: 2026-12-24T10:51:36Z
---

# L9723: Exclusion of three phase jumps at coprime type

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9723_three_jump_exclusion/_proof|_proof]]: Interval normal form, odd algebraic norm and an effective finite conductor comparison.

[[theory/models_computation/L9723_three_jump_exclusion/evidence/_index|evidence/]]: Exact integer and rational checks; the prose states the infinite reductions and remaining limitations.

***

The [_proof.md](_proof.md) proves the statement at author standing, tier 0.
There is no independent or formal verification and no novelty claim.

The only external quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published all-height bound with exponent 13.3]],
specialized to E ln 2-n ln 3. Its printed statement is checked;
its proof is imported, not reconstructed here. The unspecified-threshold
7.616 companion is not used. No other claim is needed for this proof.

[The evidence](evidence/main.py) checks the complete n<600 reduction,
the four exceptional interval norms, small-word normal forms and exact
norm inequalities. Its finite scope and the infinite bridge are separate.

## Roadmap

The three-jump exclusion is complete at author standing. A general
ordinary source need not have coprime counts or three jumps. The
[[research/models_computation/native_offset_descent/closed_decoders/class_minima/_index|proper-divisor minimum argument]]
still lacks a restriction placing every relevant ordinary source in a
covered class. This theorem is not a universal decoder or a proof of L526.

[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_index|L15012 (tier 0, author-recorded) identifies the three-jump words]]:
up to rotation they are exactly the single-lift words of
[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997]]
and the positive raised-intercept words of
[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065]].
So in each cell with gcd(n,E)=1, n<E<2n and D>0, each of the three
exclusions implies the other two.
