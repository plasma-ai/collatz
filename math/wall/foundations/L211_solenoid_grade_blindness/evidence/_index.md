---
name: wall/foundations/L211_solenoid_grade_blindness/evidence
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
updated: 2026-07-23T21:51:35Z
---

# wall/foundations/L211_solenoid_grade_blindness/evidence

[[wall/foundations/L211_solenoid_grade_blindness/_index|..]]

[[wall/foundations/L211_solenoid_grade_blindness/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, well under a
second): the telescoping identity n_k = q_k n_0 + c rho_k/2^E on
every realized Syracuse segment of both signs (odd seeds to 401,
depth 12), word-level rho-linearity and Z[1/6]-membership over all
words to k = 5, the free-trajectory twin at non-Z[1/6] rational
seeds, the mod-5^4 sharp-edge contrast with both legs as independent
exact trajectories, and the congruence faces (general segments,
INTO-1 chains, and the 7 -> 11 -> 17 endpoint witness).

***

Check protocol: `python3 main.py --quick` sweeps odd seeds
|n_0| <= 201 to depth 10 and words to k = 4 (~0.1 s); default = full
sweeps seeds to 401, depth 12 (9648 segments -- the identity, the
general congruence face, and the INTO-1 face all run on the same
sweep), and words to k = 5 (9330 words) (~0.2 s). The free-twin,
mod-5^4 contrast, and endpoint-witness legs are identical in both
modes; 9 checks, exit 0 = green.
