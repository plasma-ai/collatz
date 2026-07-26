---
name: g2_divergence/bx/L103_level3_phase_engine/evidence
desc: |
  Machine evidence for L103: the level-3 system derived from
  scratch both gauges with the level-2 projection cross-check, the
  36 floor inequalities and 18 ceiling inequalities in integers, a
  corrupted-certificate negative control, the 27/64 placement both
  sides, the gamma brackets as power comparisons, the ladder rise
  over L95's upper bracket, and the c0_3 and converted-constant
  arithmetic.
tags: []
sources: []
created: 2026-07-23T20:58:35Z
updated: 2026-07-24T01:27:34Z
---

# g2_divergence/bx/L103_level3_phase_engine/evidence

[[g2_divergence/bx/L103_level3_phase_engine/_index|..]]

[[g2_divergence/bx/L103_level3_phase_engine/evidence/main.py|main.py]]: The
level-3 transfer system re-derived from the BX algebra in both
gauges, the (T3) floor certificate at rho_cert = 1307498/10^6 (36
integer inequalities plus a negative control), the SEL ceiling
witness at r_hi = 1307500/10^6, the 2^(27/64) placement and gamma
brackets as exact power comparisons, and the c0_3 and converted
constant arithmetic. Exact integer/Fraction only.

[[g2_divergence/bx/L103_level3_phase_engine/evidence/verify/_index|verify/]]:
Second-route check for L103, preserved from the fresh-context adversarial
verification round: rho*_3 re-bracketed by power iteration from u = 1 (no pinned
vector), the adaptive-adversary count floor mod 27 to depth 48 in both gauges, a
genuine-T level-3 backward tree to depth 34 with the gamma_3 floor at every
dyadic boundary, and exact-integer placement of 2^(27/64). Exit 0 = all checks
green.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.05 s, full ~0.2 s) checks, in order: the level-3
transfer system re-derived from the BX algebra in both gauges (live
sets, determined child classes, lift-set partition, 18-cycle, the
(N,L,N,L,N,N) live pattern) with the level-2 projection reproducing
L95's tables and the negation carry of the (-1)-system onto (+1); the
floor certificate (T3) with the true min at rho_cert = 1307498/10^6,
eps = +1 with the pinned 18-value potential and eps = -1 with the
pulled-back vector verified directly (36 integer inequalities, value
multiset preserved), plus the halved-u(17) negative control; the
ceiling witness (SEL lift validity, M_SEL v <= r_hi v at
r_hi = 1307500/10^6 with v > 0); the placement r_hi^64 < 2^27 and
rho_cert^64 < 2^27; the gamma brackets (10000th powers in full mode,
1000th powers in quick); the ladder rise rho_cert > 1249866/10^6; and
the exact constants c0_3 = 3978104/13074980 in (3/10, 31/100) and
c'_3 = c0_3/rho_cert^4 in (1/10, 1).
