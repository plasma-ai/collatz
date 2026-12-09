---
name: research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence/evidence
desc: |
  Exact stdlib driver: the unimodular identity and its integer
  inverse; certified rational enclosures of lam and alpha (width
  < 1e-240); the tail splice
  alpha[3+k] = lam[5+k] for 100 terms with a shifted-splice negative
  control; low convergents of both constants re-certified by integer
  power comparisons (L261's ten reproduced); the denominator ladder;
  window-continuant equality across the splice and the reuse-law
  decomposition; p* + alpha = 1. Seven named exit-determining checks.
tags: []
sources: []
created: 2026-08-05T22:40:00Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence/evidence/main.py|main.py]]: ...

***

`main.py` (`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence/evidence/main.py [output_dir]`, a few seconds, stdlib +
`fractions` only, deterministic; the full run is the default) prints
one PASS/FAIL line per named check, a `CHECKS=/FAILURES=` count, and a
final `RESULT` line, writes a courtesy `output/results.json` snapshot,
and exits 0 exactly when every check passes. No floating point enters
any exit-determining comparison: the enclosures are integer
fixed-point series with proven tail bounds, the continued-fraction
prefixes are certified as the common prefix of the two rational
endpoints' expansions with the last two terms dropped, and every sign
of `lam - p/q` and `alpha - p/q` re-certified in E3 is decided by a
pure integer power comparison (`3^q` vs `2^p`, and `3^(2q-p)` vs
`2^(3q-p)` respectively).
