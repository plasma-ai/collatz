---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions
title: "Complete native and endpoint conventions"
desc: "Fixed-word profiles, complete originals, native cancellation and polynomial weights."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Complete native and endpoint conventions

***

[[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated lattice and original normalization]]; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the full profile conventions supply the source precision and coefficient accounting]].


Use the complete cutoff-zero profiles of L12738. Fix n>=2, one infinite
binary word epsilon, and native base b in {3,5}. Put h=b^2, q=8/h,
z=128/b^5, M=8n, C_j=sum_(a<j) epsilon_a, and

    Phi(v)=binom(v,2)+C_(M+v)-C_M,
    o_k=n^2-floor(k^2/4),
    s_k=floor(n^2+nk-3k^2/4),
    w_k=s_k-o_k=nk-ceil(k^2/2),   0<=k<=2n.

For every row i, including zero, let m_i=min_k(o_k+Phi(i-k)) and
gamma_i=max_k(s_k+Phi(i-k)). Write

    a_(i,k)=8^(o_k+Phi(i-k)-m_i) h^(gamma_i-s_k-Phi(i-k)).

A consists of rows i=1,...,n. Its saturated integer kernel Lambda has
rank n+1. Row zero is u(Z)=sum_k a_(0,k)Z_k. For nonzero Z define

    delta_b(Z)=v_b(u(Z))-min_(Z_k!=0) v_b(a_(0,k)Z_k),

with delta_b=infinity when u=0. Define I(B) as the index of the full
column image of a full-row-rank integer matrix B. By [[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_index|L12750 identifies complete projection ideals with full column-index quotients]], the primitive endpoint
ideal is g_0=I(A_without_0)/I(A). This g_0 is not the upper envelope
gamma_0. The coefficient norm is F_b(Z)=max_k |Z_k|/h^w_k.

The complete original maps are

    r_k=8^o_k Z_k/h^s_k,
    Q(X)=sum_k r_k(q^M X)^k,
    S_j(X)=sum_(a=0)^j q^(binom(a,2)+C_a) X^a,
    P(X)=sum_k r_k(q^M X)^k S_(M-k)(X),
    (A_orig,B_orig)=b^E(P(z),Q(z)),   E=68n^2+46n.

These are integral at both native bases. The denominator exponent of
a P term of total degree j<=M is
2s_k+16nk+5j+(j-k)(j-k-1)+2C_(j-k). It increases with j and is at
most 64n^2+48n+k^2-k+2s_k<=68n^2+46n=E at j=M, using
C_(M-k)<=M-k. The Q term has smaller exponent. All other factors
are integral powers of two. Thus the same E clears every native
denominator, including at five.

In native three the bounded digit lift obeys H<=F_3+4n^2. On one unchanged
eligible positive ordinary ramp m_j=j+1+epsilon_j, and only
then, the fixed pin p=1+b_0>=129 gives an integer
ell=A_orig-pB_orig with v2(ell)>=W0, where

    W0=120n^2+75n+7+3n(n-1)/2.

The direct real bound is |ell|<=5(1+p)F_3 3^E q^(n^2). Its credit is

    Credit(n)=(118.5-66 log2 3)n^2+(73.5-46 log2 3)n+7-log2 5.

The leading coefficient is 13.892475... . The analogous native-five
coefficient is 118.5-66 log2 5<0. A formal word or a finite lift does not
acquire the unchanged ordinary source needed for W0.

For the ternary endpoint construction use

    theta_k=9^(-w_k) q^(8nk-floor(k^2/4)) z^k,
    t(Z)=sum_(k=1)^(2n) theta_k |Z_k|,
    Cstar=243/115,   beta=(129-Cstar)/(129+Cstar).

For symbolic coefficient constructions put

    B_(a,k)(T)=T^e_(a,k),
    e_(a,k)=floor((k-2a-1)^2/4)+C_(9n-3a)-C_(9n-a-k),
    0<=a<=n, 0<=k<=2n.

Rows a<n are the imposed rows in reverse order; a=n is row zero.
For integer polynomials V_k, use U(T)=sum_k B_(n,k)(T)V_k(T),
D=max_(V_k!=0)(degree V_k-w_k), and
M_V=max_k sum_j abs([T^j]V_k). The letter V avoids confusion with the
original numerator P(X). All logarithms in price statements are base two.
