---
name: research/g0_cycles/difference_lattice_autocorrelation_l135/doors/ascent_control
desc: |
  Door (open): the exact missing inequality of the separation route.
  Any bound log_2 A <= f(m, K) with f sublinear in K/m collapses the
  ceiling family K < c(m)*m*delta^m to K = O(m*(log K + f)) --
  through this claim's Part C or the minima-spread ceiling. The
  bound is provably closure-global: no local or word-side proof can
  exist, and even granted, the route still needs floor growth or an
  m-aware margin bound.
tags: []
sources: []
status: open
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T21:06:23Z
---

# research/g0_cycles/difference_lattice_autocorrelation_l135/doors/ascent_control

[[research/g0_cycles/difference_lattice_autocorrelation_l135/doors/_index|..]]

***

**Status: open.**

**The target.** Prove ascent control: a bound
log_2 A <= f(m, K) on the all-element spread A = x_max/x_min of a
nontrivial positive T-cycle, with f sublinear in K/m. Any such bound
collapses the exponential ceiling family K < c(m)*m*delta^m (the
Simons--de Weger/Hercher ladder shape, delta = log_2 3) to
K = O(m*(log K + f(m, K))) -- already through
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's minima-spread
ceiling]] (since the minima spread R satisfies R <= A), or
equivalently through
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135
Part C's independent separation route]].

**What is known about its shape.** The bound is closure-global:
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118's joint-local
blindness theorem]] shows every tower shape is realized by
integer orbit segments at every scale, so no local or word-side
argument -- nothing that reads only bounded-depth cylinder data or
the word combinatorics without closure -- can prove it. Any proof
must consume the closure of the cycle equation globally.

**What it would not finish.** Even granted, ascent control does not
close the cycle route: the crossing of the collapsed ceiling against
the linear floor K > 1.7095*m still needs floor growth (raising the
verified lower bound on cycle elements) or an m-aware margin bound
(a margin lower bound that grows with m) -- the same two escapes that
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136's Q7-ladder no-go
proves unavoidable]] for the whole published per-m transfer family at the
published floor, where the second is named word-aware margin (a margin
lower bound that sees the parity word, not K alone).
This door is a necessary input, not a finish line.
