---
name: wall/foundations/L211_solenoid_grade_blindness/leads/nonsingular_category_twin_blindness/evidence
desc: |
  Machine leg for the negation-conjugacy discharge and the
  filtered-rate extension: exact replay of phi T_+ = T_- phi on
  integer orbits of both signs, the Haar cylinder bijection at
  every level k <= 12, the recorded cycle transports, and the
  filtered-return dichotomy legs (dense-return realization,
  word-length wandering intervals, basis shear).
tags: []
sources: []
created: 2026-07-29T13:20:10Z
updated: 2026-07-29T13:20:10Z
---

# wall/foundations/L211_solenoid_grade_blindness/leads/nonsingular_category_twin_blindness/evidence

[[wall/foundations/L211_solenoid_grade_blindness/leads/nonsingular_category_twin_blindness/_index|..]]

[[wall/foundations/L211_solenoid_grade_blindness/leads/nonsingular_category_twin_blindness/evidence/main.py|main.py]]:
The conjugacy legs replay the discharge exactly: T_-^k(-n) = -T_+^k(n)
on 32,000 integer orbit steps with parity preserved throughout; x -> -x
permutes the residues mod 2^k for every k <= 12 (cylinders to cylinders
of equal Haar measure); and the recorded cycle transports -5 <-> 5
(parity word 110) and -17 <-> 17 (parity word 11110111000),
letter-for-letter. The dichotomy legs certify the filtered-rate
extension: the dense-return realization of all 81 slopes with
|a|,|b| <= 4 inside a fixed positive-measure set, the wandering
intervals for the word-length balls of radius 2, 3, 4 (16/52/160
non-identity elements, no image meets the interval), and the
{2,3}/{2,6} basis shear of the record thresholds. Deterministic,
standard library only, under a minute; exit 0 = every exact check
passes; accepts --output for the JSON results path. The script is
byte-identical to the
[[spine_potential/L529_no_divergent_orbit/leads/dissipative_skew_product_frame/evidence/_index|L529
skew-frame lead's evidence]] driver, whose remaining legs serve that
entry's obstruction record.

***

main.py is self-contained (no util/ tree); every comparison is exact
rational or integer arithmetic, no floating-point decisions.
