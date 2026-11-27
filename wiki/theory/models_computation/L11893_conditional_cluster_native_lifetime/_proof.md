---
name: theory/models_computation/L11893_conditional_cluster_native_lifetime/_proof
desc: "Evertse Corollary 1 conditionally bounds native lifetimes with a fixed number of minority clusters."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11893_conditional_cluster_native_lifetime/_proof

***

The external premise is Evertse (1984), Corollary 1, at the held library
standing: statement checked; proof not independently verified. It asserts
finiteness of primitive nondegenerate zero-sum integer tuples whose product of
S-free parts is <=c times norm^d, for d<1. It supplies no effective size bound.
[[../library/evertse_1984_sums_of_s_units/corollary_1|The held Corollary 1 states the external premise and its read standing]].

For k>=1 ones at a=j_1<...<j_k=b, put t=N-1-b. Leading/trailing zeros give
g_0=8^a u, g_N=9^t w for positive integers u,w. In

    8^N g_N -9^N g_0 -sum_i 9^(N-1-j_i)8^j_i=0,

the gcd is exactly 8^a9^t: deposits are S-units and the extreme deposits
realize the minimum 2- and 3-adic valuations. There is no proper zero subsum,
since only the first term is positive. The normalized norm is T=8^(N-a)w
and its product of {2,3}-free parts is <=uw. Outside finitely many normalized
tuples, T^d<uw. With h=log_8(g_0+1), beta=log_8(r), the bounds
log_8 u<=h-a and log_8 w<=h+beta N yield

    [d-(1-d)beta]N < (2-d)h.

Taking d close enough to one gives N<=(1+epsilon)h+C(k,epsilon).
Exceptional normalized tuples have bounded T, hence bounded N-a, and a<=h.
For zero minorities use G_j=g_j+1 and 8G_(j+1)=9G_j-z_j. The positive
term becomes 9^N G_0; its norm still dominates 8^(N-a)w, which suffices.
Constant tapes are elementary. The constant is ineffective.

For at most k clusters of total span ell, a cluster deposit is
8^s9^(N-1-t)P_c with 0<P_c<9^(ell_c). Choose span endpoints at minority
digits, so P_c is coprime to six. The full gcd is 8^a9^t D, where D divides
u,w and each P_c. This extra common factor must not be discarded.
After normalization, norm>=8^(N-a)w/D and the S-free product is at most
uw prod_c P_c / D^(k+2). The nonexceptional inequality therefore gives

    [d-(1-d)beta]N
      < (2-d)h+lambda ell-(k+2-d)log_8 D
      <= (2-d)h+lambda ell,   lambda=log_8 9.

For exceptional tuples D<=u implies N<=h+C. Thus

    N <= (1+epsilon)(h+lambda ell)+C(k,epsilon)

holds conditionally on the source theorem. This normalization controls no growing number of clusters.
[[theory/models_computation/L11885_two_minority_native_floor/_index|L11885 settles two-minority affordability without this external premise]].
