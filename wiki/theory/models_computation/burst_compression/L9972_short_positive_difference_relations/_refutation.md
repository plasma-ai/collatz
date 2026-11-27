---
name: theory/models_computation/burst_compression/L9972_short_positive_difference_relations/_refutation
title: "Every binary difference matrix has a positive relation within width three m: refutation"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Every binary difference matrix has a positive relation within width three m: refutation

***

Both assertions are false. At $m=8$, take

```
s = 11111101101010110011000010000000
f = (-15, -32, -40, -48, -52, -41, -28, -15).
```

The 24 entries of $f^TD$ are

```
(13,26,9,20,16,7,1,1,1,1,1,1,5,1,25,27,1,12,19,4,4,8,8,17).
```

They are strictly positive. For every nonzero $\beta\ge0$,
$f^TD\beta>0$, so $D\beta\ne0$ even over the reals.

The smaller width assertion already fails at $m=5$, with

```
s = 111101100100011
f = (-6,-9,-10,-5,-2)
f^T D = (3,5,1,2,2,6,1,1,1,1).
```

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] verifies every integer dot product; no numerical optimization
result is used as a certificate.

The proposed application was $\gamma=(1-Y)\beta$, $\beta\ge0$,
so that $\sum_i\gamma_i\zeta_{i+r}
=\sum_i\beta_i(\zeta_{i+r}-\zeta_{i+r+1})<0$ on a positive
increasing macro orbit. The counterexamples block these two universal
support cutoffs, not every larger support or a different nonvanishing
construction. A repair of width $W$ must pay its actual support and
integer height; a sufficient available margin has the form
$m\log_2Q-(W-1)\log_2(P/Q)-\log_2\|\beta\|_1
-\log_2(C(1+P/Q))$, with the full original-source constant $C$.
