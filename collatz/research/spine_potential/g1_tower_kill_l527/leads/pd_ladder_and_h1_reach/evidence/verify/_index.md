---
name: research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/verify
desc: |
  Independent verification leg adopted from the post-repair verifier
  (its first subject, freeze 7840f2ce): a disjoint finite-state attack on the
  schedule-family theorem — exhausts every nondecreasing five-block
  prefix with depths in {21..25}, constructs each greedy word by exact
  integer power tests, recovers the schedule backwards from maximal
  runs, and compares complete finite factor sets with the claimed
  uniform quadratic ceiling. Named red input --mutate-head.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/verify

[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/verify/disjoint_schedule_space.py|disjoint_schedule_space.py]]: ...

***

## The adopted keeper leg

`disjoint_schedule_space.py` is the post-repair verifier's disjoint
keeper leg for the schedule-family section (the independent post-repair
verifier's first subject, judged at freeze
`7840f2ce30cbd07cdf88029c005e29590e612c18`), adopted whole and
preserved runnable; the checks are never edited (a check that needs
changing gets a new leg). It imports no author evidence module and is
structurally disjoint from the author legs: instead of sampling the
five logarithmic parameter rays of `family_certificate.py`, it exhausts
every nondecreasing five-block prefix with depths in `{21, ..., 25}`,
appends a fixed eventual-unit-step tail, constructs each greedy word
with exact integer power tests, reads the schedule backwards from
maximal runs, enumerates complete finite factor sets, and compares them
with the claimed uniform quadratic ceiling. The computation is a
bounded falsification search, not a proof of the infinite theorem.

Run, from the repository root (stdlib only, under a second):

```
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/evidence/verify/disjoint_schedule_space.py
```

It ends `OVERALL=PASS` (exit 0) after 17,325 tail-pd integer
comparisons and 4,032 exact factor-set checks (maximum finite factor
count 105 at prefix `(21, 21, 22, 23, 25)`, `K = 32`; symbolic bound
difference at `K = 1` is 65 with forward difference `446K + 442 > 0`).
The named failing input is `--mutate-head`: flipping the first word bit
must fail at reverse schedule recovery; the leg exits 1.
