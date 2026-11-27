---
name: theory/models_computation/burst_compression/L11438_integer_span_consumer
title: An integer span and rank consumer
desc: "An integer span and rank consumer."
tags: []
sources: []
id: L11438
statement: "Let A>B>0 be coprime integers and let positive integers x_m satisfy B x_(m+1)=A x_m+c_m for all m>=0, where c_m lies in a finite positive alphabet. Put r=A/B and Gamma=x_0+A^(-1) sum_(i>=0)c_i r^(-i). For integers kappa>=1, a>=kappa+1 and b>=a-1, let T=(c_(j-k)) with b+1<=j<=b+kappa and 0<=k<=a, and D=(c_(j-k)) with b+1<=j<=b+kappa+1 and 1<=k<=a. Every integer Q in ker T with norm_1(Q) Gamma r^(b+1)<B^kappa annihilates the corresponding kappa+1 orbit rows. If these Q span ker T over Q, then rank D<=rank T."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# An integer span and rank consumer

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11438_integer_span_consumer/_proof|_proof]]: Exact argument and limitations for an integer span and rank consumer.

***

Let A>B>0 be coprime integers and let positive integers x_m satisfy B x_(m+1)=A x_m+c_m for all m>=0, where c_m lies in a finite positive alphabet. Put r=A/B and Gamma=x_0+A^(-1) sum_(i>=0)c_i r^(-i). For integers kappa>=1, a>=kappa+1 and b>=a-1, let T=(c_(j-k)) with b+1<=j<=b+kappa and 0<=k<=a, and D=(c_(j-k)) with b+1<=j<=b+kappa+1 and 1<=k<=a. Every integer Q in ker T with norm_1(Q) Gamma r^(b+1)<B^kappa annihilates the corresponding kappa+1 orbit rows. If these Q span ker T over Q, then rank D<=rank T.

Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L11438_integer_span_consumer/_proof|proof]] retains the hypotheses and exact scope. No independent or formal verification is claimed.

## Roadmap

The stated result is closed at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/remaining_gap|whole-target sketch]] keeps every cofinal supplier and acquisition obligation open.
