---
name: theory/models_computation/burst_compression/L4468_paid_ramp_window_certificate
title: "A uniform certificate for paid ramp windows"
desc: "Gaussian forms give an explicit same-original inequality and exclude a sparse aperiodic perturbation class."
tags: []
sources: []
id: L4468
statement: |
  Let b_0,b_1,... be one positive integer accelerated orbit from L4467,
  and P_s=product_{j<s}(2^(3m_j+4)/3^(2m_j+3)). If
  m_{s+j}=a*j+c for 0<=j<2n+1, with a,c,n>=1, set
  V=3*a*n*(3*n+1)/2+(3*c+4)*(2*n+1) and
  E=2*a*n^2+(2*c+3)*n. Then
  V-E*log2(3)+log2(P_s)-22 <= log2(b_0+2).
  Consequently no positive ordinary source has m_j=j+1+epsilon_j,
  epsilon_j in {0,1}, if epsilon is constant on
  [s,s+2*ceil(s/32)+1) for arbitrarily large s.
status: proved
tier: 0
depends_on: [L4467]
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T21:05:44Z
---

# A uniform certificate for paid ramp windows

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4468_paid_ramp_window_certificate/_proof|_proof]]: Gaussian forms give an explicit same-original inequality and exclude a sparse aperiodic perturbation class.

***

**Statement.** Let b_0,b_1,... be one positive integer accelerated orbit from L4467,
and P_s=product_{j<s}(2^(3m_j+4)/3^(2m_j+3)). If
m_{s+j}=a*j+c for 0<=j<2n+1, with a,c,n>=1, set
V=3*a*n*(3*n+1)/2+(3*c+4)*(2*n+1) and
E=2*a*n^2+(2*c+3)*n. Then
V-E*log2(3)+log2(P_s)-22 <= log2(b_0+2).
Consequently no positive ordinary source has m_j=j+1+epsilon_j,
epsilon_j in {0,1}, if epsilon is constant on
[s,s+2*ceil(s/32)+1) for arbitrarily large s.

**Current verification record.** Author-recorded, tier 0. The
[[theory/models_computation/burst_compression/L4468_paid_ramp_window_certificate/_proof|complete argument]] has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/evidence/_index|exact arithmetic checks]] retain
the full denominators, primitive gcds, actual source costs and cycle controls.
They test finite instances and do not verify the infinite proof independently.

## Roadmap

**Dependency roles.** [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467 supplies the exact accelerated orbit, successor guards and telescoping source identity]] used to pay for moving the window start.

The stated result has no unresolved step in the author argument. Its scope
and the open implications toward L4465 and L528 are distinguished in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|whole proof sketch]].
