---
name: g2_divergence/b2/L434_tao_consumption_map/evidence
desc: |
  Machine evidence for L434: exact TV tables of the class Syracuse
  variable (m <= 4, truncation tail accounted) certifying the
  non-decay correction, unit support and the permanent mod-3 skew at
  law level, beta-symmetry of the TV distance, the T1 Hoeffding and
  R-dichotomy arithmetic, and the anchored gap law by exhaustive
  enumeration.
tags: []
sources: []
created: 2026-07-23T22:49:18Z
updated: 2026-07-24T00:56:00Z
---

# g2_divergence/b2/L434_tao_consumption_map/evidence

[[g2_divergence/b2/L434_tao_consumption_map/_index|..]]

[[g2_divergence/b2/L434_tao_consumption_map/evidence/main.py|main.py]]: Exact
truncated distribution tables of the class Syracuse variable F_m^1(G) on Z/3^m
(m <= 4, gap-sum cutoff L = 40 with the tail mass exact): the TV-to-uniform
non-decay certificate, unit support with the permanent (0, 1/3, 2/3) mod-3
marginal and the 1/3 floor, beta-scaling equality of truncated TV, T1's
Hoeffding and R-dichotomy arithmetic, and the anchored geometric gap law by
exhaustive enumeration. ~0.1 s quick, ~0.4 s full.

[[g2_divergence/b2/L434_tao_consumption_map/evidence/verify/_index|verify/]]:
Second-route check for L434, preserved from the fresh-context adversarial
verification round: exhaustive machine verification of T1 Step 1's load-bearing
gap-reversal identity (unchecked by the primary evidence), an exact full-law
computation of TV(F_2^1, U) = 29/63 by an independent period-6 residue-class
route, exact Bin/Geom duality, and rotation invariance across beta. Exit
0 = attack fails to kill.

***

One entry point. `main.py` computes the truncated law of F_m^beta(G)
in exact rational arithmetic (no floats): the TV-to-uniform tables
for m = 1..4 with the truncation tail accounted (the non-decay
certificate is TV_4 - tail_4 > TV_1 + tail_1, immune to truncation
error), mass exactly 0 on 3 Z/3^m and the (0, 1/3, 2/3) mod-3
marginal, exact equality of the beta = +1 and beta = -1 TV
distances, the Hoeffding exponent chain and Step-2 dichotomy
arithmetic of T1 as integer sweeps, and the anchored gap law
P(last m gaps = t) = 2^(-sum t) by exhaustive enumeration of
anchored words. Runtime ~0.1 s (--quick, gap-sum cutoff 24) /
~0.4 s (default, cutoff 40 as documented); deterministic; exit 0 iff
every check passes.
