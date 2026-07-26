---
name: g2_divergence/b1/L192_bs4_excursion_profile/evidence
desc: |
  Machine evidence for L192: every T(p) demand-table cell certified
  as an enclosure of (1000/4947) p^(5/6) by integer
  cross-multiplication, the cadence constants 10^(5/6) and 6^(5/6)
  as enclosures with the exact slope identity (T(6p)/T(p))^6 = 6^5,
  the worked kill index p*(703, 3) = 11,243,492 (minimality +
  assembled contradiction + seed monotonicity), and the 27-orbit
  anchor sanity (max ratio exactly 3^32/2^44, clearing the weak
  p = 41 demand). 9 checks, exact arithmetic, no floats.
tags: []
sources: []
created: 2026-07-23T22:09:25Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/b1/L192_bs4_excursion_profile/evidence

[[g2_divergence/b1/L192_bs4_excursion_profile/_index|..]]

[[g2_divergence/b1/L192_bs4_excursion_profile/evidence/main.py|main.py]]: Nine
exact checks (exit 0 = green, ~0.05 s): every T(p) demand-table cell certified
as an enclosure of (1000/4947) p^(5/6) by integer cross-multiplication, the
cadence constants 10^(5/6) and 6^(5/6) with the slope-exactness identity, the
worked kill index p*(703, 3) = 11,243,492 with minimality and seed
monotonicity, and the 27-orbit anchor sanity (max prefix ratio exactly
3^32/2^44).

[[g2_divergence/b1/L192_bs4_excursion_profile/evidence/verify/_index|verify/]]:
Second-route check for L192 from the fresh-context adversarial round:
independent recomputation of all 27 demand-table cells by a different method
(log_6 enclosures via binary search on integer powers; p^(5/6) via scaled
integer 6th roots), including the 18 D-demand display cells the primary never
certifies, plus the cadence displays, the log_6 display constants, and the
on-page relative-slack claim decided true at 1.691e-4. Exit 0 = all attacks
survived.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0
= green; ~0.05 s, `--quick` identical) checks, in order: the nine
T(p) table cells as certified enclosures; the two cadence constants
as enclosures plus the slope-exactness identity; the worked kill
index p*(703, 3) = 11,243,492 with minimality, the assembled
contradiction inequality at p*, and seed monotonicity on a battery;
and the 27-orbit anchor sanity (41 blocks, max prefix ratio exactly
3^32/2^44, clearing the weak p = 41 demand at x_0 = 27).
