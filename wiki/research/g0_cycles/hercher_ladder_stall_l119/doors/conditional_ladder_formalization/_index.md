---
name: research/g0_cycles/hercher_ladder_stall_l119/doors/conditional_ladder_formalization
desc: |
  Door (open): mint the Hercher ladder as a conditional kernel
  theorem -- "(verified floor >= 2^71 - 1) -> no m-cycles with
  m <= 91" plus per-m conditionals for m = 92.. keyed to their
  certified floor prices -- so every future raise of the verified
  floor drops into a waiting kernel theorem instead of a paper
  argument. The kernel eats the continued-fraction and
  reciprocal-sum inequalities cheaply; formalization work only, no
  research risk.
tags: []
sources: []
status: open
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T20:58:16Z
---

# research/g0_cycles/hercher_ladder_stall_l119/doors/conditional_ladder_formalization

[[research/g0_cycles/hercher_ladder_stall_l119/doors/_index|..]]

***

**Status: open.**

**The idea.** Hercher's m <= 91 exclusion reduces to
continued-fraction and reciprocal-sum inequalities for log_2 3 at
heights a proof kernel checks cheaply (multi-megabit integer
arithmetic in fractions of a second), plus the verification-floor
hypothesis. Mint the conditional theorem "(floor >= 2^71 - 1) ->
no m-cycles with m <= 91" at kernel grade, together with the per-m
conditional rows for m = 92 and beyond keyed to their certified
floor prices (m = 92 fires at X_0 = 2^74 - 1; one-bit brackets
b = 74, 75, 75, 76, ... for m = 92..100 per part E of
[[theory/g0_cycles/L119_hercher_ladder_stall/_proof|L119's proof]]).
Every future raise of the verified floor then lands in a waiting
kernel theorem instead of a fresh paper argument.

**Shape of the work.** Formalization only, essentially no compute and
no research risk: the analytic
ingredients (Theorem 21's width bound, Lemma 22's least-denominator
step, the SdW entry and ceiling bands) are all certified-rational
statements, and the ladder itself is a short iteration. The honest
obstruction inventory: the Thm-21 proof gap and its repair
(Theorem 21', L183) means the formalization should target the
repaired width -- which is strictly tighter at every calibration
round and machine-checked to cover Thm 23 and Cor 24 rows 1-3 --
rather than the printed step. A first test: formalize the m = 92
K-row inequality alone and kernel-check that
it fires at X_0 = 2^74 - 1. Existing public Lean claims about
Collatz cycle exclusions should be vetted first -- the task may
partially collapse to an ingestion audit.

**What it consumes.** The inputs of L119's conditionality stack: the
verification floor, Theorem 21 (targeted at L183's repaired width) with
Lemma 22, and the printed SdW entry and ceiling bounds. None is a
uniform margin lower bound, so the route avoids the margin class that
[[research/g0_cycles/hercher_ladder_stall_l119/doors/margin_route_uniformity/_index|the
walled door]] kills, by construction. Per-witness integrality
exclusions (the divisibility 2^{K+L} - 3^K | cycle constant per witness)
belong to
[[research/g0_cycles/hercher_ladder_stall_l119/doors/integrality_at_witnessed_convergents/_index|the
surviving amplifier route]]; once proved, they can be minted in the
same kernel development.
