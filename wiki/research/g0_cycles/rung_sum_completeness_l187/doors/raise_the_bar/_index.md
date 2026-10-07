---
name: research/g0_cycles/rung_sum_completeness_l187/doors/raise_the_bar
desc: |
  Walled door: raise the completeness bar above eps* = beta_18 +
  beta_21 at the (19, 22) instance. Cannot work by exact attainment:
  q_21 - q_18 (support {17, 20}) has margin exactly eps*, so any bar
  above eps* admits a hit outside the {q_19, q_21} pair set. Walled
  by L188's anchor-floor theorem (F(17) at cap 22 exactly attained).
tags: []
sources: []
status: walled
created: 2026-07-23T16:21:07Z
updated: 2026-10-07T21:00:56Z
---

# research/g0_cycles/rung_sum_completeness_l187/doors/raise_the_bar

[[research/g0_cycles/rung_sum_completeness_l187/doors/_index|..]]

***

The natural strengthening -- keep the pair-set conclusion, push the bar
up -- is dead, and not by failure to find a proof: the bar is exactly
attained. The witness b* = q_21 - q_18 = q_17 + q_20 has
delta(b*) = eps* as an integer form identity and support {17, 20},
violating the pair-set shape the moment the bar passes eps* (the hit
condition delta(b) < bar is strict). This is the anchor floor F(17) at
cap 22 of
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]], exactly
attained by its convergent-difference witness; the wall is that
theorem, not a search horizon. L187's evidence checks the attainment
identity and the strict exclusion of b*, and that a bar widened to
beta_17 + beta_21 admits hits outside the pair set.

What survives above eps* is a different theorem shape, not a bigger
bar on this one: L188's support theorem with even-site floors, where
the hit set acquires even-contaminated members and the pure two-rung
description of this claim is a continued-fraction coincidence of the
(19, 22) instance (a_21 = 1 kills the band's one even site).
