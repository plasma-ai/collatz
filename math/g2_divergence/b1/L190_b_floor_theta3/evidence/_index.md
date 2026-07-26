---
name: g2_divergence/b1/L190_b_floor_theta3/evidence
desc: |
  Machine evidence for L190: the exact c_3 pin with certified
  decimal enclosure, the provenance identity (c_3 c_max)^256 2^3576
  <= 3^149 tying c_3 to L148's Step F certificate, exponent
  ordering, the two crossover brackets involving 149/256, the
  pointwise-max ladder at sample scales, bridge hygiene, the
  end-to-end floor battery at even roots m' = 3m+1 (arrival-point
  reduction, real-x resolution), and the sterile-root control. 19
  checks, exact arithmetic, no floats.
tags: []
sources: []
created: 2026-07-23T21:58:56Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/b1/L190_b_floor_theta3/evidence

[[g2_divergence/b1/L190_b_floor_theta3/_index|..]]

[[g2_divergence/b1/L190_b_floor_theta3/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~1 s --quick, ~25 s full): the c_3
pin with certified decimal enclosure and ladder price c_3 < c_* < 1/4, the
provenance identity (c_3 c_max)^256 2^3576 <= 3^149 tying c_3 to L148's
Step F certificate, the exponent ordering and both crossover brackets at
common denominator 1280, the pointwise-max ladder at six sample scales,
bridge hygiene, the floor (iii) battery at even roots m' = 3m + 1 by
arrival-point reduction at real-x resolution, and the sterile control
where the floor must fail at the root 3. No floats.

[[g2_divergence/b1/L190_b_floor_theta3/evidence/verify/_index|verify/]]:
Second-route check for L190 from the fresh-context adversarial round: an
independent high-precision enclosure of the irrational Step-F value certifying
c_3's tightness (relative gap 1.94e-17; a 1-ulp bump overshoots), exact
crossover points by binary search on the D = 1280 comparison (both inside the
claimed brackets), the vacuity boundary (the floor demand crosses 1 only at
x/m' ~ 5.6e7), and a 50-root sparse fertile battery. Exit 0 = all attacks
survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~1 s, full ~25 s) checks, in order: the c_3 enclosure
3.0869e-5 < c_3 < 3.0870e-5 and the ladder price c_3 < c_* < 1/4;
the provenance identity (c_3 c_max)^256 2^3576 <= 3^149 with c_max
from L148's Step F (the same integer-power cross-check L148's own
evidence runs); the exponent ordering 9/40 < 27/64 < 149/256; the
crossover brackets t*(27/64 -> 149/256) in (1.0e13, 1.1e13) and
t*(9/40 -> 149/256) in (8e10, 9e10) at common exponent denominator
1280; the pointwise-max ladder at six sample scales; the mod-3
bridge hygiene; the floor (iii) end-to-end at real-x resolution on
a battery of even roots m' = 3m + 1 (forward-sweep predecessor
enumeration -- an undercount is a-fortiori safe -- with the
arrival-point reduction covering every real x in [m', X]); and the
sterile control at the root 3 (exact ray count 61 at x = 3 * 2^60
violates the floor, so the 3-does-not-divide hypothesis is
load-bearing).
