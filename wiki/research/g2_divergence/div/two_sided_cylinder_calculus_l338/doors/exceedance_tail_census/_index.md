---
name: research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/exceedance_tail_census
desc: |
  Open door: extend the exact per-block max-dwell census beyond
  j = 4096 (observed cost scaling ~ j^2.7) to test the exceedance
  tail P(M_j >= L** + k) ~ c 3^{-k} against the corrected margin
  distribution, and state the block-form coupling conjecture: any
  exceedance bound g(j) << 2^{beta j} (beta < 1) closes the hover
  channel through L335's hover-kill criterion.
tags: []
sources: []
status: open
created: 2026-07-24T00:44:26Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/exceedance_tail_census

[[research/g2_divergence/div/two_sided_cylinder_calculus_l338/doors/_index|..]]

***

Status: **open**.

The recorded census (corrected numbers of record on the claim
index: 1027 blocks, margins M_j - L** in [-5, +3], geometric-looking
tail {+3: 2, +2: 6, +1: 30, ...}) calibrates but does not prove an
exceedance law. The door has two halves:

1. **Census extension.** Push the exact census to j ~ 2^12..2^13
   (recorded cost scaling ~ j^2.7) and test P(M_j >= L**(j) + k)
   ~ c 3^{-k} -- the 30 -> 6 -> 2 tail decays at roughly that rate
   in range, with a loud small-count caveat.
2. **Block-form coupling conjecture.** Any proved exceedance bound
   of the form: per-block hover exceedance beyond L**(j) at most
   g(j) with g(j) << 2^{beta j} for some beta < 1, closes the hover
   channel through the widened hover-kill criterion of
   [[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
   (its (f): any beta < 1 suffices). The census half informs the
   exponent; the conjecture half is where a theorem would land.

The recorded continuation-ratio calibration (P(cont|low) = 0.5031 vs 1/2,
P(cont|high) = 0.2498 vs 1/4, residue-conditionally unbiased to three decimals)
says the exceedance tail behaves like the exact 1/3 null in census range --
calibration of the target, not progress on it. Related do-not-pursue routes
(dwell caps from word combinatorics alone) are already walled on
[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/word_combinatorial_hover_caps/_index|L329's
word-combinatorial door]]; this door does not reopen them.
