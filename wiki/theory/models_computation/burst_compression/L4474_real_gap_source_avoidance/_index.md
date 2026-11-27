---
name: theory/models_computation/burst_compression/L4474_real_gap_source_avoidance
title: "An explicit real-gap source-avoidance criterion"
desc: "A rational real-remainder bound gives a paid one-vector consumer; its uniform supplier remains open."
tags: []
sources: []
id: L4474
statement: |
  Let epsilon be an infinite binary sequence, C_j=sum_{i<j}epsilon_i,
  q=8/9, z=128/243 and F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)X^j.
  For n>=1, M=8n and d=2n let a nonzero integral vector r satisfy
  Q(X)=sum_{k=0}^d r_k*q^(kM)*X^k, P=[QF]_(degree<=M), and
  ord_0(QF-P)>=M+n+1. Put N=||r||_infinity, t=q^M*z and
  rho=(2n+1)*q^(40n^2+4n-1)*z^(9n+1)/(1-t).
  At the real place, |F(z)*Q(z)-P(z)|<=N*rho and 1<F(z)<2.
  If |Q(z)|>N*rho/126 then P(z)-w*Q(z) is nonzero for every integer
  w>=129 or w<=-127. The condition sum_{k>h}|r_k|t^(k-h)<=|r_h|/2,
  where h is the first nonzero index, implies that strict inequality;
  so does |r_0|>3tN. Cofinal vectors meeting the real-gap condition and
  with V-log2(5N*3^E) tending to infinity exclude a fixed integer value
  w in those ranges for the two-adic F(z), where E=68n^2+46n and
  V=120n^2+75n+7.
status: proved
tier: 0
depends_on: ["L4470"]
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:39:26Z
---

# An explicit real-gap source-avoidance criterion

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4474_real_gap_source_avoidance/_proof|_proof]]: Consecutive cancellations give a rational remainder bound, while the cone gives an explicit relative lower bound for Q.

***

**Statement.** Let epsilon be an infinite binary sequence, C_j=sum_{i<j}epsilon_i, q=8/9, z=128/243 and F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)X^j. For n>=1, M=8n and d=2n let a nonzero integral vector r satisfy Q(X)=sum_{k=0}^d r_k*q^(kM)*X^k, P=[QF]_(degree<=M), and ord_0(QF-P)>=M+n+1. Put N=||r||_infinity, t=q^M*z and rho=(2n+1)*q^(40n^2+4n-1)*z^(9n+1)/(1-t). At the real place, |F(z)*Q(z)-P(z)|<=N*rho and 1<F(z)<2. If |Q(z)|>N*rho/126 then P(z)-w*Q(z) is nonzero for every integer w>=129 or w<=-127. The condition sum_{k>h}|r_k|t^(k-h)<=|r_h|/2, where h is the first nonzero index, implies that strict inequality; so does |r_0|>3tN. Cofinal vectors meeting the real-gap condition and with V-log2(5N*3^E) tending to infinity exclude a fixed integer value w in those ranges for the two-adic F(z), where E=68n^2+46n and V=120n^2+75n+7.

**Current verification record.** Author-recorded, tier 0. The complete argument has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|exact refinements checker]] retains the local words, complete coefficients, denominators, full evaluated gcds and finite coverage. Finite tests do not replace the infinite argument.

The [proof](_proof.md) bounds the real remainder and uses it only to make an
ordinary integer form nonzero. It never equates real and two-adic sums.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the complete integer denominator and two-adic precision]].

## Roadmap

Cofinal existence inside a paid coefficient budget is open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/_index|selection and polynomial repairs]] separate this supplier
from the cone sufficient condition and from full spanning. The general no-33
and H2 coverage problems remain open.
