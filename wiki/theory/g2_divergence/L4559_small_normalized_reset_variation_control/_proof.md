---
name: theory/g2_divergence/L4559_small_normalized_reset_variation_control/_proof
title: "Proof of L4559"
desc: "Exact argument and scope of L4559."
tags: []
sources: []
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:05:28Z
---

# Proof of L4559

***

Resetting delta to zero at every actual point removes
all of the content of (1). For any two positive trajectories set

~~~text
a_t=(y_t+1)/(x_t+1), b_t=a_t-1, delta_t=0.           (9)
~~~


It fits each endpoint, but an input zero/output one changes the forced
gap to -3a_t/2 before the reset. Even small total normalized drift of
C_t cannot repair the lost common-one-interval argument.

Here is an infinite formal control with actual positive real branch
solutions, not an ordinary integer orbit. Use the L4551 tapes, for
successive u>=68,

~~~text
Y_u=1^(56u) 0^(32u),
X_u=1^(21u) 0 1^(35u-1) 0^(32u-1) 1.
~~~


X is H2, Y is H1, and their odd-count discrepancy is 0 or -1.
Both multipliers tend to infinity. Give them any positive real starts
n,m and use (9). The normalized shifted values obey the exact identity

~~~text
K_x(t)=(x_t+1)/P_x(t)
      =n+1+sum_(j<t, input bit j=0) 1/P_x(j),        (10)
~~~


and analogously for y. Put q=(2^88/3^56)^68<1/2. In a Y stage the
sum of reciprocal prefix multipliers is less than 5 divided by the
stage-start multiplier: the increasing-one part costs less than 3,
and the decreasing-zero part less than 2. Stage-start multipliers
increase by at least q^(-1), and P_x>=P_y/3. Therefore

~~~text
sum_j 1/P_y(j)<10,  sum_j 1/P_x(j)<30.
~~~


Since C_t=K_y(t)/K_x(t), monotonicity of each K gives

~~~text
sum_t |log C_(t+1)-log C_t|
   <=log(K_y(infinity)/K_y(0))+log(K_x(infinity)/K_x(0))
   <10/(m+1)+30/(n+1).                              (11)
~~~


This can be arbitrarily small. The gaps are identically zero, slopes
positive, normalized C bounded, and both real trajectories diverge,
yet the formal H2/H1 mismatch remains. Thus small normalized variation
does not supply H2 transport without an additional ordinary-integer
argument or a condition on where resets occur. The fixed-integer
supplier has not been refuted by this formal control.

L4551 supplies the two formal horn conclusions and multiplier growth for these exact words. The shifted histories are positive for positive real starts, and their shifted values are at least their starting shifted value times the diverging multiplier. They therefore diverge as real branch solutions. A finite word w of length L and affine numerators (A,C) is realized by the positive integer (-C*A^(-1) mod 2^L)+k*2^L. Choosing k=2 for X and k=1 for Y of the same length makes the second source smaller. This constructs finite witnesses only.


## Scope and controls

This is a countermodel only for a formal relaxation of the reset consumer. It is not a divergent integer counterexample. It does not rule out arithmetic constraints on one ordinary source or resets restricted to separated sufficiently long windows.
