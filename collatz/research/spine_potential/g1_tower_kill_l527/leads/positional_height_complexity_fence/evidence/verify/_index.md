---
name: research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/verify
desc: |
  Independent verification leg adopted from the post-repair verifier
  (its second subject, freeze 7840f2ce): the exact keeper computation behind
  the page's repaired EXTREMAL approach clause — exact LP vertices, a
  17,583-state suffix automaton agreeing with the closed factor
  formula at K = 64..1024, the exact i = 58 counterexample to
  "approached from below," and the proved nonnegative increment
  putting every i >= 58 ratio above 19/10. Named red input
  --drop-hereditary.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/verify

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/verify/disjoint_lp_and_automaton.py|disjoint_lp_and_automaton.py]]: ...

***

## The adopted keeper leg

`disjoint_lp_and_automaton.py` is the post-repair verifier's disjoint
keeper leg (the independent post-repair verifier's second subject,
judged at freeze `7840f2ce30cbd07cdf88029c005e29590e612c18`), adopted
whole and preserved runnable; the checks
are never edited (a check that needs changing gets a new leg). It is
structurally disjoint from the author evidence: the author leg uses
direct substring sets and a discretized dynamic program, this leg
enumerates all vertices of the two normalized linear programs over
`Fraction` and counts finite-word factors with a suffix automaton,
importing no author evidence module.

Run, from the repository root (stdlib only, under a second):

```
python3 collatz/research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/verify/disjoint_lp_and_automaton.py
```

It prints the exact LP vertices (Case A minimum `9/10`, Case B minimum
`11/12`), the suffix-automaton/closed-formula agreement at
`K = 64, 128, 256, 512, 1024` with counts `(91, 215, 465, 949, 1943)`,
and the exact-clause exhibits, ending `OVERALL=PASS` (exit 0):

1. `i = 58`: exact integer recursion gives `d_58 = 157782180676562`,
   `K_58 = 157782180676564`, `p(K_58) = 299786143285472`, so
   `10p − 19K = 4` and the ratio `74946535821368/39445545169141`
   exceeds `19/10` — the exact counterexample to the page's earlier
   "approached from below" clause.
2. The proved nonnegative increment
   `Δ_{i+1} − Δ_i = 10 d_{i−1} − 9(d_{i+1} − d_i) + 10 >= 0`
   (`Δ_i = 10 p(K_i) − 19 K_i`), making every `i >= 58` ratio strictly
   above `19/10`.
3. A far exact ratio lying `43/2973782496141968882380` above `19/10`,
   so the refutation does not touch convergence to the limit.

The named failing input is `--drop-hereditary`: removing the hereditary
constraint `m >= (5/2)u` drops Case B's exact minimum to `3/4`; the leg
prints `OVERALL=FAIL` and exits 1.
