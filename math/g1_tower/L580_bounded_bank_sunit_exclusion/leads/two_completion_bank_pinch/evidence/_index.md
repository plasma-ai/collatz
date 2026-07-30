---
name: g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/evidence
desc: |
  Exact-arithmetic execution of the two-completion pinch: certified
  rational-interval logs, the L328 lower bound against the LTE /
  Bugeaud-Laurent upper bound, explicit depth cutoffs and exhaustive
  solution sets for all sixteen 3-power-ratio bank cells with both
  banks <= 15, a real ceiling-inflation mutation, and an independent
  orbit-simulation verify leg that never uses THEOREM U to find a
  successor.
tags: []
sources: []
created: 2026-07-30T04:52:24Z
updated: 2026-07-30T05:35:20Z
---

# g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/evidence

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/_index|..]]

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/evidence/main.py|main.py]]: The cutoff driver: certified margins and monotonicity from exact
rational log intervals, exhaustive enumeration below every cutoff,
the inflated-ceiling mutation control, and the sixteen-cell table.

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/two_completion_bank_pinch/evidence/verify/_index|verify/]]: The disjoint orbit-simulation crosscheck: walks anchor pairs on
real T-orbits (never using the closed form to find a successor),
confirms the closed form on 11,491,567 pairs, and finds exactly
the six proved 3-power-ratio hops with banks at most 15.

***

**`main.py`** (about 65 s; `--max-mantissa 15` is the default scope). For
every ordered bank cell with both mantissas odd and at most the scope and
with ratio a power of 3, it computes the certified depth cutoff, exhaustively
enumerates every hop below it, re-checks THEOREM U's identity on the integers
for each hop found, records whether each source anchor's orbit reaches 1, and
spot-certifies the exclusion at the cutoff, cutoff+1, cutoff+10 and ten times
the cutoff. Sentinel `W1_THREE_POWER_RATIO_CUTOFF_PASS cells=16`.
All arithmetic is Python integers plus `Fraction` intervals from the atanh
series; every bound entering an inequality is replaced by the rational that
makes the conclusion conservative. The **mutation** inflates the 2-adic
ceiling to 10000 and requires the margin to go negative -- the pinch has to
depend on the ceiling, not merely coexist with it.

**`verify/main.py`** (about 9 s at `--max-seed 1000000`). The structurally
disjoint leg: it iterates the shortcut map on real seeds, reads the anchor
sequence off the orbit, and never uses THEOREM U to *find* a successor --
only to check the one the orbit produced. It reports the closed-form
mismatch count (must be 0) and the set of 3-power-ratio bank hops it sees,
which must equal the proved complete set. Sentinel
`W1_ORBIT_CROSSCHECK_PASS pairs=11491567` at the default seed range.
