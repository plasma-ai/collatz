---
name: theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_proof
title: "Complete integral lifts for the evaluated profile lattice \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-31T22:10:48Z
---

# Complete integral lifts for the evaluated profile lattice — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

Define m_i=min_k(o_k+Phi(i-k)), g_i=max_k(s_k+Phi(i-k)) and

    A_(i,k)=8^(o_k+Phi(i-k)-m_i) h^(g_i-s_k-Phi(i-k)).

All entries are integers. Multiplying evaluated equation i by
h^(g_i+t)/8^m_i shows that R_k(q)=8^o_k Z_k/h^(s_k+t) satisfies every
equation exactly when A Z=0. The matrix and its saturated kernel are
independent of t. On columns 2,4,...,2n the exponent matrix is strictly
Monge: the slopes Phi(v+1)-Phi(v)=v+epsilon_(M+v) increase strictly over
a displacement of two. Uncrossing any nonidentity permutation strictly
decreases its exponent sum. The order-preserving determinant term is
therefore uniquely smallest in two-adic valuation, so rank A=n.

For any integer Z and width w>=0, construct P in Z[Y] by taking at each
remaining degree r a coefficient congruent to the residual integer
modulo 8 nearest to that residual divided by h^r. Replace the residual
by (residual-coefficient*h^r)/8. This is integral because h=1 modulo 8.
The new normalized residual has magnitude at most h/2. Thus

    h^w P(8/h)=Z,
    ||P||_1<=|Z|/h^w+(h+7)w/2.

The first coefficient costs at most |Z|/h^w+4; subsequent nonfinal
coefficients cost at most (h+7)/2 and the final integer at most (h-1)/2.
For w=0 take P=Z. Apply this to each width w_k+t and multiply by Y^o_k.
This proves integral surjectivity, including every boundary and lift cost.

Write F(Z)=max_k|Z_k|/h^w_k. Then |R_k(q)|<=h^(-t)F(Z)q^o_k.

For integrality, R_k(q) has b-adic denominator exponent at most
2(s_k+t). A summand of P_(R(q))(z) is
R_k(q)q^(Mk)z^k q^(binom(a,2)+C_a)z^a with 0<=a<=M-k, of denominator
exponent at most 2(s_k+t)+(2M+5)k+a(a-1)+2C_a+5a. Since C_a<=a and
a(a-1)+7a increases with a, this is at most

    2(s_k+t)+(2M+5)k+(M-k)(M-k-1)+7(M-k)
      =2t+M^2+6M+(k^2-k+2s_k)<=E+2t,

because k^2-k+2s_k<=4n^2-2n=d^2-d. The summands of Q_(R(q))(z) are the
cases a=0. Only powers of b are counted, so for b=3 and b=5 the factor
b^(E+2t) clears every summand, and the complete uniform originals are
integral. The inequality o_k+Mk>=n^2 and the two real geometric sums
give

    max(|Omega_t(R)|)<=5 F(Z)b^E q^(n^2).

For precision, write (A_original,B_original)=Omega_t(R). Then
B_original F_2(z)-A_original is b^(E+2t) times the two-adic value at z
of the tail Q_(R(q))F-P_(R(q)), and b^(E+2t) is odd. The lower profile
gives v2(R_k(q))>=3o_k>=3(n^2-k^2/4).
The n evaluated equations cancel precisely the tail coefficients
M+1,...,M+n, so the first surviving index is ell=M+n+1=9n+1. There the
term from column k has valuation at least

    3[o_k+Mk+binom(ell-k,2)]+7ell,

since the omitted contribution 3C_(ell-k) is nonnegative. As
binom(ell,2)-binom(M+1,2)-nM=(n^2+n)/2,

    o_k+Mk+binom(ell-k,2)-[nM+binom(M+1,2)]
      >=(3n^2+n)/2+k^2/4-(n+1/2)k,

which decreases on 0<=k<=2n to n(n-1)/2. Since
3[nM+binom(M+1,2)]+7ell=V, every term at ell has valuation at least
V+3n(n-1)/2=W0. Passing from ell to ell+1 raises the bound in column k
by 3(ell-k)+7>0, so every later tail term also has valuation at least
W0. The calculation uses only the coefficient windows and the evaluated
vanishings, and v2(q)=3, v2(z)=7 for both b=3 and b=5.
L9978 supplies the full original-map rank two on the point kernel.

For fixed Z, increasing t multiplies R(q) by h^(-t), which is cancelled
by b^(2t) in Omega_t. Thus the uniform pair is independent of the cutoff.
Every native-five calculation uses its own matrix A and full native factors.
