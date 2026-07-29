---
name: g0_cycles/L349_ccet_order_leverage/evidence
desc: |
  Machine evidence for L349, exact integers and rationals: every S2
  clause against direct box counts over the odd divisors of 2^E - 9,
  the XOR classification over every prime with 9 in <2> in range
  (full mode reproduces the 30,611-prime census below 500,000), the
  exact-integer Ramanujan-sum J1(ii) second moment, the Theorem J
  bound at r = 3 and r = 5, the three exact r = 3 sharpness
  equalities, and the r = 2 failure of the bound.
tags: []
sources: []
created: 2026-07-24T12:50:00Z
updated: 2026-07-24T12:24:31Z
---

# g0_cycles/L349_ccet_order_leverage/evidence

[[g0_cycles/L349_ccet_order_leverage/_index|..]]

[[g0_cycles/L349_ccet_order_leverage/evidence/main.py|main.py]]:
Exact-arithmetic verifier (exit 0 = green, ~0.2 s --quick, ~0.5 s full):
the S2/S2'/S2'' antipode and zero-fiber laws over odd divisors of
2^E - 9, the XOR classification of primes with 9 in <2> (full-mode census
below 500,000: 30,611 primes), the exact-integer Ramanujan-sum second
moment J1(ii), Theorem J's deviation bound at r = 3 and r = 5 with exact
rational sharpness at m = 35, 77, 385, and the r = 2 failure control at
m = 127.

***

Run `python3 main.py` (full) or `python3 main.py --quick` (reduced
ranges). Both modes green: 15 checks quick, 16 full.
