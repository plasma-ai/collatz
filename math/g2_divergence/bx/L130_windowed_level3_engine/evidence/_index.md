---
name: g2_divergence/bx/L130_windowed_level3_engine/evidence
desc: |
  Machine evidence for L130: the level-3 tables derived from scratch
  both gauges, the booking-validity integers (affine absorption,
  3^64 > 2^101), the 36 exact (T3R) floor inequalities, the ceiling
  witness with exact geometric tail bound both gauges, the placement
  and bracket bigints (7/16, 27/64, 0.4393, 0.4495), the constant
  arithmetic (c_w > 2^-20, GT conversion), and three negative
  controls.
tags: []
sources: []
created: 2026-07-23T21:15:01Z
updated: 2026-07-24T03:42:02Z
---

# g2_divergence/bx/L130_windowed_level3_engine/evidence

[[g2_divergence/bx/L130_windowed_level3_engine/_index|..]]

[[g2_divergence/bx/L130_windowed_level3_engine/evidence/main.py|main.py]]:
Exact rational re-derivation of the level-3 transfer system in both gauges, the
Lemma B booking inequality, the T3R floor certificate, the placement and
ceiling bigint digit certificates with the SEL ceiling witness, the c_w > 2^-20
constants, and three negative controls.

[[g2_divergence/bx/L130_windowed_level3_engine/evidence/verify/_index|verify/]]:
Second-route check for L130 from the fresh-context adversarial round: an
own-code value-iteration/bisection bracket on the min-lift transfer operator
implemented from the _proof.md text (threshold and gamma* inside the claimed
bracket, both gauges), an exact adversarial DP computing the minimum frontier
count over ALL per-node lift policies (meets the theorem's demand at all 18 root
classes, both gauges), and boundary probes. Exit 0 = all attacks survived.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~1 s, full ~3 s) checks, in order: the level-3
transfer tables re-derived from the BX algebra in both gauges (live
set, determined child classes, lift-set partition, 18-cycle, negation
carry); the booking validity of Lemma B (affine absorption
(2/3)y + (4/3)C1 <= (4/3)y iff y >= 2C1 with tightness at the floor,
and the grid step 3^64 > 2^101); the floor certificate (T3R) at
q_cert = 100477/10^5 with the true min over lifts, window P = 40,
eps = +1 with the pinned 18-value potential and eps = -1 with the
pulled-back vector verified directly (36 exact inequalities, value
multiset preserved, u_min = 3361877, u_max = 10^7); the placement
bigints (q_cert^1024 > 2^7, q_cert^4096 > 2^27, the 7/16-vs-0.3869
digit comparisons, (13075/10^4)^16 < 2^7, and the left bracket digit
q_cert^640000 > 2^4393 in full mode / the 0.439 digit in quick); the
ceiling witness (SEL validity and format-stability, the pinned
positive witness with the exact geometric TAIL bound at
q_hi = 100488/10^5 in both gauges, bracket orientation, and the
ceiling digit q_hi^128000 < 2^899 in full mode / the 0.45 digit in
quick); the constants (q_cert^2524 < 2^18 with the 2523 edge-gain
identity, c_w > 2^-20, gamma_w < 1/2 so the GT conversion costs
< 4x and c'_w > 2^-22); and three negative controls (corrupted
potential, rate one step up, wrong live set).
