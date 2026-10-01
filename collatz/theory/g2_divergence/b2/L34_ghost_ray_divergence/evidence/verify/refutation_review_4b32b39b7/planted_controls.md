---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review_4b32b39b7/planted_controls
title: 'Planted-control mutations of the author''s evidence/main.py (copies; the extraction is untouched)'
desc: |
  The reviewer's planted-controls record for L34 at 4b32b39b7: for each
  of the eight one-line mutations of a copy of the author's
  evidence/main.py (P1 to P8), the changed line before and after, the exit
  code and the failing checks; P5 exits 0 (Finding 3).
tags: []
sources: []
created: 2026-09-18T21:15:24Z
updated: 2026-09-18T21:15:24Z
---

# Planted-control mutations of the author's evidence/main.py (copies; the extraction is untouched)

***

## P1
< E_NUM, E_DEN = 271828183, 10 ** 8
> E_NUM, E_DEN = 28, 10
exit: 1
  [FAIL] (5/4)^9 >= e^2 (so 1/ln(5/4) <= 4.5), e <= 2.71828183
  [FAIL] (9/8)^17 >= e^2 (so 1/ln(9/8) <= 8.5)
FAILURES (2 of 18 checks): (5/4)^9 >= e^2 (so 1/ln(5/4) <= 4.5), e <= 2.71828183, (9/8)^17 >= e^2 (so 1/ln(9/8) <= 8.5)

## P2
<     return (3 * e + 1) // 2 if letter == 1 else (e + 1) // 2
>     return (3 * e) // 2 if letter == 1 else e // 2
exit: 1
  [FAIL] recorded prefix 4, 6, 9, 14, 21, 32, 48, 72
  [FAIL] (1,1,0) block starts grow by >= 9/8 (exact)
ray_count_le: block start failed to increase -- corrupted step rule

## P3
<     d = [4]
>     d = [5]
exit: 1
  [FAIL] recorded prefix 4, 6, 9, 14, 21, 32, 48, 72
FAILURES (1 of 18 checks): recorded prefix 4, 6, 9, 14, 21, 32, 48, 72

## P4
<                   c4 == 3689)
>                   c4 == 3688)
exit: 1
  [FAIL] u = 0^7 1^12: exactly 3,689 ray points <= 10^4
FAILURES (1 of 18 checks): u = 0^7 1^12: exactly 3,689 ray points <= 10^4

## P5
<                       and ghosts ** 2 <= 81 * N            # <= 9 sqrt(N)
>                       and ghosts ** 2 <= 1 * N            # <= 9 sqrt(N)
exit: 0

## P6
<     u_bad = (0,) * 7 + (1,) * 12
>     u_bad = (0,) * 7 + (1,) * 11
exit: 1
ray_count_le: block start failed to increase -- corrupted step rule

## P7
<                   and c ** 2 <= 3600 * N                  # <= 60 sqrt(N)
>                   and c ** 2 <= 25 * N                  # <= 60 sqrt(N)
exit: 1
  [FAIL] (1,1,0) counts within 51 N^(1/2) + 3 and the (60, 60) budgets for N in [4, 100, 10000]
FAILURES (1 of 18 checks): (1,1,0) counts within 51 N^(1/2) + 3 and the (60, 60) budgets for N in [4, 100, 10000]

## P8
<     u110 = (1, 1, 0)
>     u110 = (1, 0, 0)
exit: 1
ray_count_le: block start failed to increase -- corrupted step rule

