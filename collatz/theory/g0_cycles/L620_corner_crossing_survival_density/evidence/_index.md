---
name: theory/g0_cycles/L620_corner_crossing_survival_density/evidence
desc: |
  L620's engines (stdlib, exact integers/Fraction). main.py checks
  part (A) exhaustively, part (B) on real cell instances, the
  shat_1/shat_2 partial sums, and the population law and growth
  constant against certified counts. sigma3_exact.py, independent
  with no shared code, re-derives the partial sums, brackets sigma_3
  one-sidedly, and validates Lemma E's depth-3 DP bound, plus planted
  controls. bracket_check.py re-derives the certified brackets from
  part (C)'s law by direct enumeration.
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
