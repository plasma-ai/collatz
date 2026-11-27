---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/growing_orders
title: "Growing orders with paid source eligibility"
desc: "A conditional growing-order consumer, with full tail and source costs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Growing orders with paid source eligibility

***

Complete author conditional construction, tier 0. The selected same-source rate is open.

Let one positive ordinary infinite binary path have a>b, b a power of
two, and M>0. Keep x=b/a, r=a/b, c=M/(a-b), its one xi, and the
actual y_n=xi*r^n-tau_n with 0<=tau_n<=c. For columns (m,d), m>=1,
let the contribution at the initial source be the backward d-th
difference at time m+d. Then

    nabla^d y_(m+d) >= xi*r^m*(r-1)^d - c*2^(d-1).

For d=1 the actual difference is always positive by the recurrence.
For all higher orders the displayed strict inequality is a sufficient
source-independent eligibility test once the SAME xi is fixed. At
fixed r,c,xi, the needed lower cutoff m_0(D) is O(D). It cannot be
omitted at finite scales, especially when r is close to one.

Choose nonnegative integer coefficients c_(m,d) in the combined K-row
contact kernel, using only eligible columns, with d<=D_K and m+d<=h+1.
Map them to B by

    B(X)=sum_(m,d) c_(m,d) X^(h+1-m-d) (1-X)^d.

Every coefficient index lies in 0,...,h since m>=1. This gives

    S_(h+1)>0, b^K divides S_(h+1),
    r^(h+1)B(x)=sum c_(m,d) r^m (r-1)^d,
    Q(B)<=sum c_(m,d) 2^(d-1)<=2^(D_K-1) H,
    H=sum c_(m,d).

Divide by the entire coefficient gcd of B as well as any earlier
coefficient-vector content. Mixed factors can create additional B
content even when gcd(c)=1; it is not enough to divide only gcd(c).
Every division improves the same original-source price and preserves
strict source positivity. The unrefunded bound is already sufficient:

    0<S/b^K <= xi*r^(h+1)*H/b^K + c*2^(D_K-1)*H/a^K.

Suppose D_K=o(K), h/K<=lambda+o(1), and along unbounded selected K

    log H <= K*(log b-lambda*log r-epsilon), epsilon>0.

Then the value term tends to zero, with the fixed xi retained. The
tail exponent is at most D_K log 2-K*((lambda+1)log r+epsilon), up
to lower-order terms, and also tends to minus infinity. Thus the
consumer contradicts a nonzero integer. The same complete-basis
rounding lemma as L11074 applies for each K, but its Bmass and margin
now depend on D_K as well and require their OWN upper bound.

Taking D_K=ceil(log2(K+1)) pays the eligibility cutoff and the 2^D_K
tail at sublinear exponential cost. No theorem forces such faces at
this order budget or bounds their complete-basis mass and margin.
The fixed-D obstruction does not refute this specified rule. Conversely,
merely saying D_K tends to infinity is insufficient, by diagonalization
of that obstruction's thresholds.



The [[theory/g2_divergence/L11078_fixed_order_positive_face_barrier/_index|fixed-order separator theorem]] rules out every fixed bank and some slowly growing banks. It does not refute the specified logarithmic order. The [[theory/g2_divergence/L11079_primitive_positive_face_projection/_index|primitive projection construction]] removes the reciprocal-margin cost when only a source-nonzero integer vector is needed, and retains the complete mass-and-margin calculation for a positive lift.
