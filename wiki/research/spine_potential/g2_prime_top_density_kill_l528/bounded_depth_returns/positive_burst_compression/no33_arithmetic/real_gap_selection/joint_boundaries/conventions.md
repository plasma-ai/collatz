---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions
title: "Joint profile conventions"
desc: "The literal integral coefficient body, evaluation kernels, Gaussian rows and full original prices."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Joint profile conventions

***

Fix one infinite binary word epsilon_j, j>=0, and C_j=sum_(a<j)epsilon_a.
For n>=2 put M=8n, d=2n, q=8/9, z=128/243, and

    Phi(h)=binom(h,2)+C_(M+h)-C_M,
    T_(i,k)=Y^Phi(i-k), 1<=i<=n, 0<=k<=2n,
    o_k=n^2-floor(k^2/4),
    s_k=floor(n^2+nk-3k^2/4),
    B_t={R in Q[Y]^(2n+1): TR=0, ord R_k>=o_k, deg R_k<=s_k+t},
    L_t=B_t intersect Z[Y]^(2n+1).

Zero coordinates meet every order and degree bound. T may be Laurent; multiply
each equation by a monomial to obtain the same coefficient kernel. Every
coefficient equation is retained. The local input is the word at indices
6n+1,...,9n-1, but original evaluation always uses the complete prefix.
A full-profile construction is not automatically in a proper selected module:
all its additional quotient equations must still be imposed and paid.

For the lower-profile polynomial module, let mu_i be its shifted minimal
indices with shifted degree max_k(deg R_k-s_k). Its rank is n+1 and

    dim B_t=sum_i max(0,t-mu_i+1).

The least t giving full point rank n+1 at q is mu_max. Indeed,

    ker(R -> R(q) on B_t)=(9Y-8)B_(t-1).

A polynomial vanishing at q divides by 9Y-8, lowering its degree by one
and preserving its order. For an integral row the quotient is integral
by primitive division. Consequently the dimension increment equals point
rank. For the bottom jet J_k(R)=[Y^o_k]R_k,

    ker(J on L_t)=Y L_(t-1).

Full bottom jets modulo two suffice for full q-point rank: take a common
homogenizing degree D, divide coordinate k by 8^o_k, and reduce
9^D R_k(q)/8^o_k modulo two. The result is J_k(R) modulo two. This is only
a sufficient certificate. The corresponding top jets modulo three are
another sufficient certificate; neither certificate is necessary.

Write [n,m]_Y for the Gaussian binomial, defined by

    [0,0]_Y=1,
    [n,m]_Y=[n-1,m]_Y+Y^(n-m)[n-1,m-1]_Y,

with out-of-range entries zero. Induction gives nonnegative coefficients,
degree m(n-m), constant coefficient one, and coefficient sum binom(n,m).
The product identity

    sum_m (-1)^m Y^binom(m,2)[n,m]_Y X^m
        =product_(h=0)^(n-1)(1-Y^h X)

follows from the same recursion and proves the Gaussian kernel identities.

For an integral polynomial row R of degree D, use r=9^D R(q),
H=max_k ||R_k||_1, t_M=q^M z, and the actual partial sums

    S_j=sum_(a=0)^j q^(binom(a,2)+C_a)z^a,
    Q_r(z)=sum_k r_k t_M^k,
    P_r(z)=sum_k r_k t_M^k S_(M-k),
    E=68n^2+46n, V=120n^2+75n+7.

[[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|The profile-price theorem]] gives an integral original pair
at exponent E-2D+2t, height at most 5H 3^(E+2t)q^(n^2), and precision
at least V+3n(n-1)/2. Thus its surplus is at least

    c0*n^2+c1*n+7-log2(5)-2t log2(3)-log2(H),
    c0=118.5-66log2(3)>13.89,
    c1=73.5-46log2(3).

[[theory/models_computation/burst_compression/L9979_native_content_original_pair_price/_index|Exact native pricing]] can remove more only after proving
divisibility of both complete integers. Native five retains q=8/25,
z=128/3125, 25^D and the entire 5^E before exact division; its analogous
leading profile credit is negative. The polynomial and Newton arguments alone
do not distinguish the odd bases.

[[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|The unchanged-original integer consumer]] excludes a fixed
rational F_2(z)=u/v once two independent integral original pairs are supplied
cofinally with surplus tending to infinity. The nonzero integer vA-uB cannot
have two-adic valuation greater than its real binary size. Two pair directions
ensure at least one is nonzero. An eligible ordinary positive integer enters
through [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|the source bridge]], not through a family of words,
a two-adic integer, or the real value of the infinite series. No arbitrary-H2
extraction is asserted here.
