---
name: theory/wall/foundations/L211_solenoid_grade_blindness/evidence
desc: |
  Machine evidence for L211: the telescoping identity on realized
  segments of both signs, word-level rho-linearity and
  Z[1/6]-membership, the free-trajectory twin at non-Z[1/6] rational
  seeds, the mod-5^4 contrast with both legs run as exact
  independent trajectories, and the general-segment and INTO-1
  congruence faces with the 7 -> 11 -> 17 endpoint witness.
  Exact arithmetic; quick ~0.1 s, full ~0.2 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T21:51:35Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/foundations/L211_solenoid_grade_blindness/evidence

[[theory/wall/foundations/L211_solenoid_grade_blindness/_index|..]]

[[theory/wall/foundations/L211_solenoid_grade_blindness/evidence/main.py|main.py]]: ...

***

Check protocol, from the repository root:
`uv run --no-sync python wiki/theory/wall/foundations/L211_solenoid_grade_blindness/evidence/main.py --quick` sweeps odd seeds
|n_0| <= 201 to depth 10 and words to k = 4 (~0.1 s); default = full
sweeps seeds to 401, depth 12 (9648 segments -- the identity, the
general congruence face, and the INTO-1 face all run on the same
sweep), and words to k = 5 (9330 words) (~0.2 s). The free-twin,
mod-5^4 contrast, and endpoint-witness legs are identical in both
modes; 9 checks, exit 0 = green.
