---
name: theory/models_computation/burst_compression/L9940_shifted_deep_normality
title: "Deep Padé prices and a source-preserving normality repair"
desc: "Choosing between two adjacent truncation orders gives an injective two-dimensional bottom kernel at every odd order, with the full prefix price charged."
tags: []
sources: []
id: L9940
statement: |
  Fix an infinite binary epsilon, p in {3,5}, q=8/p^2, z=128/p^5, C_j=sum_{a<j}epsilon_a, F(X)=sum_j q^(j(j-1)/2+C_j)X^j and E_j=j^2+4j+2C_j. For n>=1, M in {8n,8n+1} and 0<=i<=floor(n/2), let K_i consist of rational R of degree at most D_i=2n-i such that Q(X)=R(q^M X) has [X^m]QF=0 for M+1-i<=m<=M+n. Set P_i=[QF]_(<=M-i), e_i=D_i(2M+5)+E_(M-2n), and V=3M(M+2n+1)/2+7(M+n+1). Then dim K_i=n+1-2i, evaluation has rank two when n-2i>=2, and for integral r in K_i, A=p^e_i P_i(z), B=p^e_i Q(z) are integers with max(|A|,|B|)<=5||r||_infinity p^e_i and v2(BF_2(z)-A)>=V. For odd n put b=(n-1)/2 and choose M=8n+delta, where delta=1 exactly when (epsilon_(8n-b-1),epsilon_(8n-b))=(1,0). Evaluation (P_b(z),Q(z)) is injective on the two-dimensional K_b. Increasing M from 8n to 8n+1 changes V by 27n+10 and e_b by 15n+6+2epsilon_(6n), so the displayed ternary precision-minus-price ceiling increases. No bound on a shortest integral basis is asserted.
status: proved
tier: 0
depends_on: ["L4470", "L4471"]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:06:33Z
---

# Deep Padé prices and a source-preserving normality repair

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9940_shifted_deep_normality/_proof|_proof]]: A convex exponent polynomial and one adjacent-center choice remove the terminal degeneracy while charging every prefix bit.

***

**Statement.** The proposition in the metadata includes the complete original
prefix in $E_{M-2n}$. The selected $M$ changes only the approximation order
for one fixed series. It does not replace its word or its integer source.
The [proof](_proof.md) also gives a nonvanishing result at the unshifted
orders $n\ge3$, $n\not\equiv1\pmod8$, and the exact terminal factor identity.

**Current verification record.** Author-recorded proof, tier 0. Exact finite
checks are supporting evidence, not independent verification.

**Dependency roles.**
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the denominator, remainder and factor-division arguments extended here]];
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies the zero-block lemma used for deep row rank]].

**How to verify.** Follow the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|shared evidence for terminal polynomials, shifted kernels and full prices]].
The quinary checks and signed cycles are retained there.

## Roadmap

The normality and price assertions are complete at author standing. An
affordable independent integral family remains a separate problem:
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/limits|the explicit determinant sufficient bound already fails on retained finite cases]].

- [x] Repair the terminal rank gap without moving the source.
- [ ] Supply cofinal paid minima, or use the separate shortest-direction criterion.
