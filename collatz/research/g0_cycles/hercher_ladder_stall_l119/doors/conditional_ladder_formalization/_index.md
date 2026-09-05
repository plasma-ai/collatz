---
name: research/g0_cycles/hercher_ladder_stall_l119/doors/conditional_ladder_formalization
desc: |
  Door (open): mint the Hercher ladder as a conditional kernel
  theorem -- "(verified floor >= 2^71 - 1) -> no m-cycles with
  m <= 91" plus per-m conditionals for m = 92.. keyed to their
  certified floor prices -- so every future floor purchase drops
  into a waiting kernel theorem instead of a paper argument. The
  kernel eats the continued-fraction and reciprocal-sum
  inequalities cheaply; weeks of formalization labor, no research
  risk.
tags: []
sources: []
status: open
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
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
b = 74, 75, 75, 76, ... for m = 92..100 per the claim's part-E
table). Every future floor purchase then lands in a waiting kernel
theorem instead of a fresh paper argument.

**Shape of the work.** Formalization labor of the order of weeks,
essentially no compute and no research risk: the analytic
ingredients (Theorem 21's width bound, Lemma 22's least-denominator
step, the SdW entry and ceiling bands) are all certified-rational
statements, and the ladder itself is a short iteration. The honest
obstruction inventory: the Thm-21 proof gap and its repair
(Theorem 21', L183) means the formalization should target the
repaired width -- which is strictly tighter at every calibration
round and machine-checked to cover the Thm-23/Cor-24 consumers --
rather than the printed step. A first test fitting in days:
formalize the m = 92 K-row inequality alone and kernel-check that
it fires at X_0 = 2^74 - 1. Existing public Lean claims about
Collatz cycle exclusions should be vetted first -- the task may
partially collapse to an ingestion audit.

**What it consumes.** Cycle-equation integrality (the divisibility
2^{K+L} - 3^K | cycle constant per witness) -- the Form C shape of
[[research/g0_cycles/hercher_ladder_stall_l119/doors/integrality_at_witnessed_convergents/_index|the
surviving amplifier route]] -- and avoids the margin class that
[[research/g0_cycles/hercher_ladder_stall_l119/doors/margin_route_uniformity/_index|the
walled door]] kills, by construction.
