---
name: theory/models_computation/burst_compression/L12758_native_adic_original_escape/_proof
title: "Native-adic escape of complete originals — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Native-adic escape of complete originals — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].


Write p_j for the coefficient of X^j in P(X) and put

    tau_(j,k)=z^j r_k q^(Mk) q^(binom(j-k,2)+C_(j-k)),
    k<=min(j,2n).

For k with Z_k nonzero, comparison with the top coefficient j=M gives

    r_k q^(Mk) q^(binom(M-k,2)+C_(M-k))=kappa a_(0,k)Z_k,
    kappa=q^(binom(M,2)+C_M)8^(m_0)h^(-gamma_0).

Let mu=min_k v_b(tau_(M,k)). Then v_b(z^M p_M)=mu+delta_b(Z).
For j<=M-1, monotonicity of C and M-k>=6n give

    v_b(tau_(j,k))-v_b(tau_(M,k))
      =5(M-j)+2[binom(M-k,2)-binom(j-k,2)]
                  +2[C_(M-k)-C_(j-k)]
      >=5+2(M-k-1)>=12n+3.

Thus all lower coefficients evaluated at z have valuation strictly above
mu+delta_b if delta_b<=12n+2. The ultrametric inequality, with a unique
least-valuation summand after grouping by j, gives
v_b(P(z))=mu+delta_b.

The k-th summand of Q(z) is tau_(k,k). Its excess valuation over tau_(M,k)
is 5(M-k)+2 binom(M-k,2)+2C_(M-k), at least 36n^2+24n. Therefore
v_b(Q(z))>v_b(P(z)). Multiplication of both by b^E preserves the strict
inequality. In particular A_orig is nonzero. Equality A_orig=pB_orig for
p in Z_(b) would give v_b(A_orig)>=v_b(B_orig), a contradiction.

The proof applies separately to b=3 and b=5. It requires all n imposed
equations and the full original normalization; it supplies no ordinary
source or real price by itself.
