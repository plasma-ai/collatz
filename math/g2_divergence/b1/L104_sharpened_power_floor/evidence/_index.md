---
name: g2_divergence/b1/L104_sharpened_power_floor/evidence
desc: |
  Machine evidence for L104: the exact rational c_* pinned with a
  certified decimal enclosure, exponent and exact-integer crossover
  arithmetic vs L81 (t* = 1869983658, certifying ~1.87e9), bridge
  hygiene, the end-to-end sharpened floor at concrete even shifted
  roots over all real x, and a sterile control showing the mod-3
  hypothesis is load-bearing. Documents the not-machine-checkable
  conditional B-side split.
tags: []
sources: []
created: 2026-07-23T20:57:32Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/b1/L104_sharpened_power_floor/evidence

[[g2_divergence/b1/L104_sharpened_power_floor/_index|..]]

[[g2_divergence/b1/L104_sharpened_power_floor/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.3 s --quick, ~9 s full): the
rational c_* pinned with a certified decimal enclosure and c_* < 1/4, the
exponent rise 27/64 > 9/40 with the 63/320 crossover exponent, the exact
crossover vs L81 at t* = 1869983658 (failing strictly at t* - 1), bridge
hygiene, inequality (iii)'s right half at real-x resolution over a battery
of even shifted roots via arrival-point reduction, and a sterile control
where the floor must fail at m = 3, 9. No floats.

[[g2_divergence/b1/L104_sharpened_power_floor/evidence/verify/_index|verify/]]:
Second-route check for L104 from the fresh-context adversarial round: a tri-page
digit-exact c_* provenance pin (L104 statement, L104 _proof.md, L52 statement
parsed and compared -- closing the primary's interval-grade-only handling), the
crossover t* recomputed by a different algorithm (direct integer 63rd root vs
binary search), and a deep-bite leg at the sparse bridge root m' = 2986 pushed
to t = 2^22, the first non-vacuous exercise of the floor's growth. Exit 0 = all
attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.3 s, full ~9 s) checks, in order: the exact rational
c_* with a certified decimal enclosure
(3.7371e-3 < c_* < 3.7373e-3) and c_* < 1/4; the exponent rise
27/64 > 9/40 and the crossover exponent 63/320; the exact integer
crossover vs L81 (least t with c_* t^(27/64) >= (1/4) t^(9/40) is
t* = 1869983658, certifying the claimed ~1.87e9, strictly failing
at t* - 1); bridge hygiene; inequality (iii)'s right half
end-to-end at real-x resolution for a battery of even shifted roots
3m + 1 (arrival-point reduction; pure-integer comparisons
i^64 b^64 (3m+1)^27 >= a^64 p^27); and a sterile control (the
sharpened floor is VIOLATED on the logarithmic rays m = 3, 9, so
the mod-3 hypothesis is load-bearing at this exponent too). The
B-side inequality N_B >= P_{m'} is conditional on a hypothetical
bad element and is not machine-checkable; the consumed floor's own
certificate lives with L52.
