---
name: theory/g0_cycles/L2316_slope_phase_identities
desc: "Exact canonical slope factorization and logarithmic phase locking give finite support-height candidates."
tags: []
sources: []
id: "L2316"
statement: "For three distinct dyadic heights, a nonzero primitive canonical triangle value satisfies N(T_ijk)=Phi(alpha,beta)*N(sigma_k-sigma_i), where sigma_t=(x_t-x_j)/(l_t-l_j), alpha=|h_i-h_j|, beta=|h_k-h_j|, and Phi=strip23(2^alpha-1)*strip23(2^beta-1)/strip23(2^gcd(alpha,beta)-1). Phi is a positive integer, equal to one exactly when alpha,beta are in {1,2}. For a positive literal 3x+1 source, log2(x_i)=log2(x_0)+i*log2(3)-s_i+epsilon_i with 0<=epsilon_i<=Lambda=E-K*log2(3). If Lambda<1, fixing exponent sums between C support labels leaves at most 3^(C-1) relative height vectors, and hence finitely many original coefficient candidates including literal ordering cases."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:25:36Z
---

# theory/g0_cycles/L2316_slope_phase_identities

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2316_slope_phase_identities/_proof|_proof]]: Exact canonical slope factorization and logarithmic phase locking give finite support-height candidates.

***

For three distinct dyadic heights, a nonzero primitive canonical triangle value satisfies N(T_ijk)=Phi(alpha,beta)*N(sigma_k-sigma_i), where sigma_t=(x_t-x_j)/(l_t-l_j), alpha=|h_i-h_j|, beta=|h_k-h_j|, and Phi=strip23(2^alpha-1)*strip23(2^beta-1)/strip23(2^gcd(alpha,beta)-1). Phi is a positive integer, equal to one exactly when alpha,beta are in {1,2}. For a positive literal 3x+1 source, log2(x_i)=log2(x_0)+i*log2(3)-s_i+epsilon_i with 0<=epsilon_i<=Lambda=E-K*log2(3). If Lambda<1, fixing exponent sums between C support labels leaves at most 3^(C-1) relative height vectors, and hence finitely many original coefficient candidates including literal ordering cases.

The [[theory/g0_cycles/L2316_slope_phase_identities/_proof|full author-recorded argument]] states the exceptions and exact hypotheses. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared exact replay]] checks the declared finite domains and retained counterexamples. Read its command and coverage before running it.

Standing: author-recorded, tier 0. No independent mathematical review or higher tier is claimed. No assertion here proves L526 or a global original-family selector.

## Roadmap

The stated result has no remaining author-proof obligation. Its uniform application is limited by the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/remaining_links|partition, boundary, and norm-gap obligations]].
