---
name: g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap
desc: |
  Exact-integer certification of clause (ii)'s first-deviation cap:
  the corner window [t_0+1, X*] is a strict sub-octave (2^73 < t_0 <
  X* < 2^74), no window integer has v_2(n+1) = 73, s_1 = 72 pins
  n = 3*2^72 - 1 uniquely, and the m = 1 gap inequality propagates
  the cap to the unconditional s_2 <= 186 ceiling (self-anchored on
  the filed 114-at-26 and superseded 190-at-74 rows).
tags: []
sources: []
created: 2026-07-30T09:55:00Z
updated: 2026-07-30T09:55:00Z
---

# g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/_index|..]]

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/main.py|main.py]]: The cap certificate: sub-octave inequalities, exact stratum
enumeration (v = 73 empty; v = 72 pins one integer), the class-size
floor formula cross-checked against brute enumeration at every
h = 60..75, and the vacuity corollary for families pinned at first
deviation 73.

[[g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/strip_narrowing.py|strip_narrowing.py]]: The implied s_2 ceiling per s_1 cap by the m = 1 gap inequality in
exact integers — reproduces the filed anchors (26 -> 114, 74 -> 190)
and certifies 72 -> 186 and 43 -> 141.

***

Every displayed cap is an exact integer comparison; no floats. The
same sub-octave arithmetic in census language is the
return_time_census_path CLOSE brick's h >= 73 emptiness (in-tree
co-discovery — this leg states it where the strip constants live).
The window floor t_0 < n is load-bearing: without it n + 1 = 2^73 is
admissible and s_1 = 73 survives.
