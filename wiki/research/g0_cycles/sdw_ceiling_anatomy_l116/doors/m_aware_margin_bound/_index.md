---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound
desc: |
  Door (open, route N2): replace the two-log margin bound by
  one whose strength grows with m. Any polynomial-type bound
  Lambda > (cK)^{-A} reproduces the A log_2 K term in the crossing
  -- a better Baker-grade constant cannot close the residual window;
  what is needed is Lambda > eta^{-K/m}-type awareness, which no
  current linear-forms technology provides. The log is structural.
tags: []
sources: []
status: open
created: 2026-07-23T17:10:00Z
updated: 2026-10-07T20:38:48Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/_index|..]]

***

**Status: open.**

**The question.** Part C's window has upper edge
m (14.3 log_2 K + log_2 R + c*), where the 14.3 = A + 1 comes from
crossing the margin lower bound Lambda > e^{-13.3(0.46057 + ln K)}
(A = 13.3, Rhin's two-log estimate) with Lambda < K/(3 z_min).
Route N2 asks for a margin bound that removes the log_2 K term.

**Comparison source.** [[../library/laurent_2008_two_logs_interpolation_ii/corollary_2|Laurent's original Corollary 2 and constants]]
is available as a statement-only extraction for this genre comparison. It does
not identify the polynomial model below as Laurent's literal statement or
verify the crossing calculation, residual window or application here.

**Why constants cannot do it.** Every bound of the
polynomial type Lambda > (cK)^{-A} -- the shape of the effective
irrationality measures such as Rhin's, whatever the constants --
yields z_min < (1/3) c^A K^{A+1} in the crossing and hence
K < m (log_2 R + (A + 1) log_2 K + const). The general two-log
bounds are weaker still: at the fixed bases 2 and 3, where its b'
grows linearly in K, Laurent's Corollary 2 has the shape
log |Lambda| >= -C (log K + O(1))^2, which puts a (log K)^2 term in
the crossing. Improving A improves
only the coefficient of the log; the residual window
(linear-in-m lower edge, m log K upper edge) survives every finite
A. Closing it from the margin side needs a lower bound that is
aware of m: Lambda > eta^{-K/m} for some eta > 1 would do -- when
K/m is bounded the margin would be bounded below, crossing with
Lambda < K/(3 z_min) into a genuine contradiction for large m. No
such bound exists in current technology: linear-forms estimates see
the pair (n, K) only through the height of the linear form, i.e.
through K, and carry no channel for the circuit count m.

**Relation to the other routes.** N1 (floor growth) and N2 are the only two
inequality shapes that close part C's window; the tower kill is orthogonal (it
removes the exponential allowance but leaves this window untouched -- part C
assumes a TOTAL kill and quantifies what remains). A margin bound aware of m
would be a statement about the 2-adic/Archimedean coupling of 2^n 3^{-K} near 1,
which is the closure object again in analytic clothing; the algebraic reading of
the same residual is
[[research/g0_cycles/joint_local_blindness_l118/doors/closure_coupled_profile_constraint/_index|L118's
closure door]].
