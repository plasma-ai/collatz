---
name: theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality
desc: "No positive orbit eventually follows the two expanding blocks."
tags: []
sources: []
id: L1206
statement: |
  No positive integer has a shortcut Collatz parity word eventually in
  {(110)^5 10,(110)^6 10}^N, where 1 denotes an odd source and 0 an even
  source. The block choices may be aperiodic. [map: shortcut T]
status: open
depends_on: []
created: 2026-10-24T11:22:40Z
updated: 2026-12-07T09:15:13Z
---

# theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality

[[theory/models_computation/guarded_mod8/_index|..]]

***

[[research/models_computation/guarded_mod8_termination/integer_subcase|The affine block reduction]] gives
y_next=a_k*y/b_k+3 for y=2(n+5), with (a_5,b_5)=(3^11,2^17) and
(a_6,b_6)=(3^13,2^20). Both slopes exceed 1. Eventually periodic block
codes are excluded by their negative rational fixed point and 2-adic
integrality. Aperiodic codes remain open. The same reduction gives the exact boundary
recurrence nu'=(3^(2a+1)*nu+1)/2^(3a'+2), after discarding at most the
first block, and the inverse attractor dimension determined by
2^(-17s)+2^(-20s)=1. Neither result excludes a positive integer.

## Standing

Open. No tier is asserted. A real-negative rational-term series can have
a positive rational 2-adic limit; the research page gives an exact example.
Its denominators are not powers of 3, so it refutes a general inference
without refuting this claim.

## Roadmap

Use the powers-of-three denominators and both block maps to exclude a
positive even-integer 2-adic value for every aperiodic code. A density bound
or a periodic-code calculation does not settle that requirement.
[[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/_index|A reduction of the aperiodic case to Padé windows of the block word]]
fails in its degenerate branch as first stated: a degenerate window need
not repeat a long factor. Its corrected lemma and its bound for
nondegenerate windows are open.
[[research/models_computation/guarded_mod8_termination/controls|The controls page lists cycles of the maps `(3x + D)/2` and `(3x - D)/2` that a proof must respect]],
and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|the page on blocks at the pole -5 reports two conditional routes to a bound polynomial in the number of blocks, for runs of length at least 3]].
Both are reports and exclude no orbit.

For aperiodic block choices,
[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]],
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]],
and
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]]
(all tier 0) now establish the first unconditional aperiodic exclusions
on file for `L1206`: every code whose occurrences of one letter agree
cofinitely with a quadratic progression has irrational 2-adic fixed
point with an explicit linear-in-precision rational height floor
(`L13593`), and explicit positive-entropy families of single-run and
generalized double-run codes are excluded (`L13594`). General aperiodic
positive-entropy codes remain open.
