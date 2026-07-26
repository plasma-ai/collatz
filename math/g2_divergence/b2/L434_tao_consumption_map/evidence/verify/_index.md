---
name: g2_divergence/b2/L434_tao_consumption_map/evidence/verify
desc: |
  Second-route check for L434, preserved from the fresh-context
  adversarial verification round: exhaustive machine verification of
  T1 Step 1's load-bearing gap-reversal identity (unchecked by the
  primary evidence), an exact full-law computation of
  TV(F_2^1, U) = 29/63 by an independent period-6 residue-class
  route, exact Bin/Geom duality, and rotation invariance across
  beta. Exit 0 = attack fails to kill.
tags: []
sources: []
created: 2026-07-24T01:05:00Z
updated: 2026-07-24T01:05:00Z
---

# g2_divergence/b2/L434_tao_consumption_map/evidence/verify

[[g2_divergence/b2/L434_tao_consumption_map/evidence/_index|..]]

[[g2_divergence/b2/L434_tao_consumption_map/evidence/verify/main.py|main.py]]: Exhaustively
machine-checks T1 Step 1's load-bearing identity
theta_m(T^k x) = F_m^beta(g_m, ..., g_1) -- the bridge the primary
evidence never machine-checks -- over all anchored words k <= 14,
m <= 5, beta in {1, 5}, reusing no evidence code. It also computes
the full law of F_2^1 on Z/9 exactly by the period-6 route
(TV(F_2, U) >= 1/3 with zero truncation), proves the Step-3
Bin/Geom duality in exact Fractions for k <= 20, m <= 6, and
extends rotation invariance to beta = 7.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b2/tao band during L434's adversarial verification round and
is committed here verbatim. It is fully independent of the primary
[[g2_divergence/b2/L434_tao_consumption_map/evidence/_index|evidence]]
harness.

**What it closes.** The one load-bearing algebraic bridge the
primary evidence does not machine-check: T1 Step 1's identity
theta_m(T^k x) = F_m^beta(g_m..g_1), verified exhaustively over all
anchored words k <= 14, m <= 5, beta in {1, 5},
theta_0-independent, with zero exceptions. The exact full-law leg
computes TV(F_2^1, U) = 29/63 with zero truncation error by the
period-6 residue classes of 2^(-h) mod 9 -- independently
confirming the truncated table and the 1/3 floor at m = 2 (the
exact value is now also pinned in the primary evidence).

**Running it.** `python3 main.py` (~0.6 s; the `--quick` flag is
accepted and ignored; exit 0 = green).
