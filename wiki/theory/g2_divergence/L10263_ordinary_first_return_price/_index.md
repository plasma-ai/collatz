---
name: theory/g2_divergence/L10263_ordinary_first_return_price
title: Original first-return cosets, exact prices and complete content
desc: |
  Original first-return cosets, exact prices and complete content.
tags: []
sources: []
id: L10263
statement: |
  Fix one positive ordinary shortcut source, shifted z=n+1>=2, with actual
  prefixes P_t=(a_t,E_t), P_t(z)=2^t z_t. At any even state y=z_T=2^e q,
  put b=3^e, K=v2(bq-1), k=e+K, w=1+(bq-1)/2^K, N=T+k,
  m=3a_T and F_i=sum_(j=0..k)c_j P_(T+j+i). The rows with F_0(z)=0,
  odd coefficient sum and F_1(z)=2^N m modulo 2^(N+1)m form a nonempty
  coset. Their complete primitive precision is N. If B_T is its least l1
  price, C_M=E_(N+1)/a_(N+1), then the minimizing row has height at most
  3^e(1+C_M)B_T and quality at least 2^N/[3^e(1+C_M)B_T]
  =(a_T/(w B_T))(z+C_M)/(1+C_M); B_T>=a_T/w.
  When K=1, put c=3^(e-1), C=4w-3. Exactly
  B_T=min_(s,t odd){q|s|+2m|t|+m_e(s(1+bq)-2bm t)}, where m_e is the
  truncated balanced ternary l1 price. Its bounds are q+2m<=B_T<=4m+4q+e+1;
  the full output gcd is m*gcd(s-4cm t,Ct). The proof gives explicit paid
  higher-precision directions and a K>=2 row of complete content m and price
  at most 16w^2+6m/w+3. No cofinal useful-height estimate is asserted.
status: proved
tier: 0
depends_on: [L4915]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:23:26Z
---

# Original first-return cosets, exact prices and complete content

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10263_ordinary_first_return_price/_proof|_proof]]: Complete author argument, original-source accounting and scope limits.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or formal verification is asserted. No infinite positive orbit is
excluded by this result.

Read [[theory/g2_divergence/L10263_ordinary_first_return_price/_proof|the proof with its exact hypotheses]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite executable evidence]] states the
checked domains, witnesses and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/_index|The original-source selection sketch]]
separates representation and complete payment from the open cofinal height
estimate.

## Roadmap

The stated result is complete at author standing. L528 and all three restricted
language exclusions remain open; the source-conditioned implication is marked
in the linked sketch.
