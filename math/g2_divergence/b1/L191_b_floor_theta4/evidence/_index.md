---
name: g2_divergence/b1/L191_b_floor_theta4/evidence
desc: |
  Machine evidence for L191: the exact c_4 pin with certified
  decimal enclosure, the provenance identity (c_4 c_max)^64 2^2460
  <= 3^41 tying c_4 to the k = 4 rung's Step-F certificate, the
  full exponent ordering, both crossover brackets (149/256 -> 41/64
  in (1e127, 1e128); 9/40 -> 41/64 in (2e27, 3e27)), the four-floor
  pointwise-max ladder, bridge hygiene, the end-to-end floor
  battery at even roots, and the sterile control at depth 2^100.
  20 checks, exact arithmetic, no floats.
tags: []
sources: []
created: 2026-07-23T22:02:31Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/b1/L191_b_floor_theta4/evidence

[[g2_divergence/b1/L191_b_floor_theta4/_index|..]]

[[g2_divergence/b1/L191_b_floor_theta4/evidence/main.py|main.py]]:
Exact-integer verifier of everything the claim adds: the pinned rational c_4
with its certified decimal enclosure and the ladder price c_4 < c_3 < c_* <
1/4, the Step-F provenance identity, the exponent ordering and crossover
brackets with the four-floor pointwise-max ladder, bridge hygiene, inequality
(iii) end-to-end on a battery of roots (Pred(m') enumerated by forward sweep
to X = 2^16), and the sterile-root control where the floor provably fails at x
= 3 * 2^100. ~1 s quick, ~5 s full.

[[g2_divergence/b1/L191_b_floor_theta4/evidence/verify/_index|verify/]]:
Second-route check for L191 from the fresh-context adversarial round: an
independent enclosure of the Step-F value K4 certifying c_4's tightness
(relative gap ~6.5e-14; a 1-ulp bump overshoots, the provenance pin
boundary-exact), exact crossover points by binary search on the D = 1280
comparison (both inside the claimed brackets), and the vacuity boundary (the c_4
demand crosses 1 only at t ~ 4.9e18). Exit 0 = all attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~1 s, full ~5 s) checks, in order: the c_4 enclosure
1.0614e-12 < c_4 < 1.0615e-12 and the ladder price c_4 < c_3 < c_*
< 1/4; the provenance identity (c_4 c_max)^64 2^2460 <= 3^41 with
c_max from the k = 4 rung's Step-F data; the full exponent ordering
9/40 < 27/64 < 149/256 < 41/64; the crossover brackets t*(149/256
-> 41/64) in (1e127, 1e128) and t*(9/40 -> 41/64) in (2e27, 3e27)
at common exponent denominator 1280; the four-floor pointwise-max
ladder at nine sample scales; the mod-3 bridge hygiene; the floor
(iii) end-to-end at real-x resolution on a battery of even roots
m' = 3m + 1 (forward-sweep predecessor enumeration with the
arrival-point reduction); and the sterile control at the root 3 --
with a depth calibration showing the ray count 61 still satisfies
this rung's floor at x = 3 * 2^60 (tiny c_4) while the exact ray
count 101 violates it at x = 3 * 2^100, so the 3-does-not-divide
hypothesis is load-bearing.
