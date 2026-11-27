---
name: theory/g2_divergence/L4359_flat_weight_selected_height_obstruction/_proof
title: "Proof: Flat normalized weights do not bound selected height"
desc: "A proved-divergent constant-multiplier integer orbit has flat source weights, bounded alignment and cofinal selectors, but every selected coefficient norm is exponential."
tags: []
sources: []
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:20:00Z
---

# Proof: Flat normalized weights do not bound selected height

***

The literal recurrence is `2x_(t+1)=3x_t+epsilon_t`, with
epsilon_t=x_t mod 2. This positive integer orbit strictly increases
and tends to infinity. Its positive tape weight from seed one is
exactly x_t. The same available residue normalization as in
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358's coefficient and mantissa calculation]]
therefore gives `u_t=floor(x_t/3^floor(log_3 x_t))` in {1,2}, full
source weights below four, and bounded integral modified digits.
For clarity the needed clock estimates follow directly here:

```text
c_t=E_t/3^t=sum_(j<t)epsilon_j 2^j/3^(j+1) in [0,1),
Q_t=log_3(1+c_t) in [0,log_3 2),
O'_t=t-a_t=ceil(t log_3 2-Q_t).
```

The increments of Q tend to zero and are nonnegative. In the
difference of two local count intervals the Q contribution has
absolute value less than log_3 2 and the ceiling contribution has
absolute value less than two. Every integer alignment spread is
therefore at most two. O'_t has the stated bounded discrepancy.

The mantissa evolves by the irrational rotation `-log_3 2` plus an
error tending to zero. The finite-net argument in L4358 applies with
R_t=1: every progression visits open arcs where the leading digit is
one and two infinitely often. Quotient parity is aperiodic. The
leading-Hankel and odd-minor argument supplies cofinal odd-next forms
with exact `v_2(N_0)=m`.

For every such form, regardless of how it was chosen,

```text
2^m <= |N_0| <= 2 sum_i |gamma_i|+|mu| <= 2H.
```

Thus H>=2^(m-1). Short homogeneous vectors may exist; they cannot
be selected at large m. No optimization experiment is needed for
this lower bound.

At times u_t=2 the depth v_2(u_t) equals one, and every future depth
is at most one. Hence `3v_2(u_(t+s))-2s<=3v_2(u_t)` for all s>=0.
Such times are cofinal by the rotation argument. This control even
has the normalized numerical pd property. It is not a Collatz
counterexample: the original map, and its residue-dependent digits,
are different. A useful restriction must retain the original +1
branch arithmetic and original return geometry.
