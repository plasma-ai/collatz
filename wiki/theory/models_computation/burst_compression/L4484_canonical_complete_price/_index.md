---
name: theory/models_computation/burst_compression/L4484_canonical_complete_price
title: "The canonical line can fail its complete evaluated price"
desc: "A Thue-Morse order-32 witness fails after the entire original denominator and full evaluated gcd are accounted for."
tags: []
sources: []
id: L4484
statement: |
  For the Thue-Morse word epsilon_j=popcount(j) mod 2, every n>=25 has
  the following property whenever the rational space described below is one dimensional.
  Put M=18n, d=2n, s=-floor(n/2), q=8/9, z=128/243 and
  u_h=h*(h-1)/2+C_{M+h}-C_M. Let r be a primitive integral generator
  supported on 0<=k<=d+s and satisfying sum_k r_k*q^u_{i-k}=0 for 1+s<=i<=n.
  Set Q(X)=sum_k r_k*q^(kM)*X^k, F(X)=sum_j q^(j*(j-1)/2+C_j)*X^j,
  P=[QF]_(degree<=M), E_*=M^2+4M+d^2+d+2C_{M-d},
  A=3^E_* P(z), B=3^E_* Q(z), g=gcd(A,B)>0, H=max(|A|,|B|)/g.
  If the two-adic remainder is nonzero and V_*=v_2(BF(z)-A), then
  H<2^(V_*-v_2(g)).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:44:11Z
---

# The canonical line can fail its complete evaluated price

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4484_canonical_complete_price/_refutation|_refutation]]: A Thue-Morse order-32 witness fails after the entire original denominator and full evaluated gcd are accounted for.

***

**Statement.** For the Thue-Morse word epsilon_j=popcount(j) mod 2, every n>=25 has the following property whenever the rational space described below is one dimensional. Put M=18n, d=2n, s=-floor(n/2), q=8/9, z=128/243 and u_h=h*(h-1)/2+C_{M+h}-C_M. Let r be a primitive integral generator supported on 0<=k<=d+s and satisfying sum_k r_k*q^u_{i-k}=0 for 1+s<=i<=n. Set Q(X)=sum_k r_k*q^(kM)*X^k, F(X)=sum_j q^(j*(j-1)/2+C_j)*X^j, P=[QF]_(degree<=M), E_*=M^2+4M+d^2+d+2C_{M-d}, A=3^E_* P(z), B=3^E_* Q(z), g=gcd(A,B)>0, H=max(|A|,|B|)/g. If the two-adic remainder is nonzero and V_*=v_2(BF(z)-A), then H<2^(V_*-v_2(g)).

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification.

The [complete argument](_refutation.md) states its hypotheses and limits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/evidence/_index|Exact replayable evidence]] checks the retained finite witnesses; it does not establish a cofinal supplier.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/_index|Tagged integral residuals]] provide a distinct tested construction. Their uniform price remains open.
