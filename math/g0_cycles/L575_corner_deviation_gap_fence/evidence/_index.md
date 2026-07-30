---
name: g0_cycles/L575_corner_deviation_gap_fence/evidence
desc: |
  Machine evidence for L575, two independently written legs: the
  fence (letter/run laws brute-forced, the repaired cell translation
  swept under v_2(n+1) < A, the predecessor witness checked outside
  that fence, and the closed-form caps
  s_2 <= 114 / 190, the s_1 >= 49 band condition, the h <= 138 comb
  cap, and the vacuity verdicts on L573/L574 -- L573's r >= 145
  tail threshold verified against its exact guard inequality rather
  than asserted as a literal comparison; 15 checks), and a
  no-shared-code re-derivation of every cap in pure integer
  arithmetic including the witness that the superseded iterated
  bound is not an element upper bound (12 checks).
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-07-30T13:12:38Z
---

# g0_cycles/L575_corner_deviation_gap_fence/evidence

[[g0_cycles/L575_corner_deviation_gap_fence/_index|..]]

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/_index|first_deviation_cap/]]: Exact-integer certification of clause (ii)'s first-deviation cap:
the corner window [t_0+1, X*] is a strict sub-octave (2^73 < t_0 <
X* < 2^74), no window integer has v_2(n+1) = 73, s_1 = 72 pins
n = 3*2^72 - 1 uniquely, and the m = 1 gap inequality propagates
the cap to the unconditional s_2 <= 186 ceiling (self-anchored on
the filed 114-at-26 and superseded 190-at-74 rows).

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~5 s; runs util/gap_bound.py
then util/independent_caps.py.

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/_index|verify/]]: Pool #3 steward's independent verification instruments for L575:
main.py (the adversarial harness; frozen-pin author re-run + planted
controls; run from the repo root with --repo-root .) and statement_strength_attack.py (the statement-strength leg). report.md is the pooled four-claim report of
record (pre-adjudication verdicts; adjudicated by the owning front,
repairs recorded on the Roadmap). The pin grades the pool #3 freeze,
not the working tree -- post-repair verification is pool #4's fresh
instrument.

***

Run `python3 main.py`; exit 0 = green (both legs must pass).
