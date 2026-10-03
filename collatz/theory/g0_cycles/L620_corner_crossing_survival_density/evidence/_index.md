---
name: theory/g0_cycles/L620_corner_crossing_survival_density/evidence
desc: |
  L620's stdlib exact-arithmetic engines. main.py checks part (A)
  exhaustively, part (B) on real cell instances, the shat_1/shat_2
  partial sums, and the population law and growth constant against
  the band-20 count and L369's certified ladder. sigma3_exact.py
  re-derives the partial sums, brackets sigma_3 one-sidedly, and
  checks Lemma E's reported depth-3 figure against that bracket, plus
  planted controls. bracket_check.py re-derives the certified brackets
  from part (C)'s law by direct enumeration.
tags: []
sources: []
created: 2026-07-31T23:24:34Z
updated: 2026-09-12T03:12:03Z
---

# theory/g0_cycles/L620_corner_crossing_survival_density/evidence

[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|..]]

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/bracket_check.py|bracket_check.py]]: ...

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/sigma3_exact.py|sigma3_exact.py]]: ...

[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/_index|verify/]]: Independent assessments and runnable verification legs for L620.
The focused conditional-certificate assessment carries no tier.

***

Both engines run standalone from the repo root on a stock Python 3
(standard library only) and must exit 0 with their expected terminal
lines. The two engines share no code; their printed `shat_1 = p/q` and
`shat_2 = p/q` rationals must agree exactly — that agreement is the
in-tree cross-implementation check.

`assets/frozen_subject_2026-09-12/` retains the nine files of the
repaired-statement examination's subject as they stood on 2026-09-12, at
their repository paths (the pages with a `.txt` suffix, so that they are not
read as live wiki pages), taken from the history on 2026-10-03 while it held
those bytes; `verify/repaired_statement/main.py` reads them from this copy.
