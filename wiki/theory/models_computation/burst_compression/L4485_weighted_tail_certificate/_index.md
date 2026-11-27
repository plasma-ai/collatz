---
name: theory/models_computation/burst_compression/L4485_weighted_tail_certificate
title: "Weighted first-tail nonvanishing"
desc: "Coordinate valuations remove forced tail content before measuring cancellation."
tags: []
sources: []
id: L4485
statement: |
  For any infinite binary sequence epsilon, put q=8/9, z=128/243,
  C_j=sum_{a<j} epsilon_a and F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)X^j.
  For n>=2 set M=18n, u_h=h*(h-1)/2+C_{M+h}-C_M,
  m_i(r)=sum_{k=0}^{2n}r_k*q^u_{i-k}, Q_r(X)=sum_k r_k*q^(k*M)*X^k,
  and P_r=[Q_r F]_{degree<=M}. If r is a nonzero integer vector with
  m_1(r)=...=m_n(r)=0, m_{n+1}(r) nonzero, and
  v_2(m_{n+1}(r))-min_{r_k!=0}(v_2(r_k)+3u_{n+1-k})<51n+10,
  then Q_r(z)F(z)-P_r(z) is nonzero in Q_2.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Weighted first-tail nonvanishing

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_proof|_proof]]: Coordinate valuations remove forced tail content before measuring cancellation.

***

**Statement.** For any infinite binary sequence epsilon, put q=8/9, z=128/243, C_j=sum_{a<j} epsilon_a and F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)X^j. For n>=2 set M=18n, u_h=h*(h-1)/2+C_{M+h}-C_M, m_i(r)=sum_{k=0}^{2n}r_k*q^u_{i-k}, Q_r(X)=sum_k r_k*q^(k*M)*X^k, and P_r=[Q_r F]_{degree<=M}. If r is a nonzero integer vector with m_1(r)=...=m_n(r)=0, m_{n+1}(r) nonzero, and v_2(m_{n+1}(r))-min_{r_k!=0}(v_2(r_k)+3u_{n+1-k})<51n+10, then Q_r(z)F(z)-P_r(z) is nonzero in Q_2.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_proof.md) states the scope and limitations. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/evidence/_index|The exact evidence]] rechecks finite instances; it does not establish a cofinal supplier.

## Roadmap

The valuation criterion is proved. [[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|A terminal support makes its excess zero on a specified parity class]]; the height of that class remains a separate question.
