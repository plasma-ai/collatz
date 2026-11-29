---
name: research/g0_cycles/q7_ladder_anatomy_l136/doors/word_aware_margin
desc: |
  Door (open): escape (N2) -- margin lower bounds that see the
  parity WORD, not just (n, K). Part D item 5 is the wall shape:
  every linear-forms-in-two-logs statement is a function of K alone,
  so it enters the family F and the witness theorem swallows it.
  Any true bound Lambda >= f(K, word data) coupling the margin to m
  or to run structure is outside F and would re-open per-m transfer.
  A lane the no-go does not touch.
tags: []
sources: []
status: open
created: 2026-07-23T16:50:00Z
updated: 2026-11-29T12:32:27Z
---

# research/g0_cycles/q7_ladder_anatomy_l136/doors/word_aware_margin

[[research/g0_cycles/q7_ladder_anatomy_l136/doors/_index|..]]

***

**Status: open.**

**The target.** Escape (N2) of
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 Part E's
profile-blind no-go]]: a true, effective margin lower bound that
consumes word data -- Lambda >= f(K, P) with
P some resolved feature of the parity word (m itself, run profile,
positional structure) that genuinely enters the bound, not merely
K = |word|_1. Any such bound sits outside the input family F by
construction (F's clause (i) admits only f(K)), so the witness
theorem says nothing about it: the convergent witnesses are integer
pairs (n, K) with NO admissible word attached at the relevant m, and
a word-aware bound is exactly the instrument that could see that.

**Why the lane is genuinely open, and hard.** m is word data; Lambda
is (n, K) data. The witness theorem formalizes their decoupling for
the whole published family: two-log linear-forms technology bounds
Lambda through the heights of log 2 and log 3 alone, so it cannot
distinguish an m = 92 candidate from an m = 10^6 candidate with the
same (n, K). Making a margin bound see the word means either a
linear-forms statement with word-indexed algebraic inputs (no such
statement exists in the literature's toolkit) or a genuinely new
mechanism coupling run structure to Diophantine approximation
quality. A cognate blindness on the 2-adic local layer is
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118's joint-local
blindness theorem]]: the joint local data of a circuit pattern,
without cyclic closure, bound no minima spread. The (N1)/(N2)
pairing has an analog on
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's ceiling anatomy]],
whose residual gap names (N1) growth of a cycle-length floor
K > ~14.3 m log_2 K and (N2) an m-aware margin lower bound.

**What entering here buys.**
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 Part D]] shows every
m-free input weakens monotonically; a word-aware margin bound is, of
the two escapes named, the one
whose strength can GROW with m. Even a weak coupling -- any true
f(K, m) increasing in m on admissible words -- breaks the monotone
weakening at item 5 and re-opens uniform-in-m transfer at fixed
floor, the exact target the R4 no-go closed for F.
