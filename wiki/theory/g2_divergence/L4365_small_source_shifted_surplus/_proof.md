---
name: theory/g2_divergence/L4365_small_source_shifted_surplus/_proof
title: "Proof: Small source bounds every shifted primitive surplus"
desc: "A small normalized source gives an upper bound on actual all-content surplus at every nonzero shift; long unit-coefficient repeated windows therefore cannot be a supplier."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# Proof: Small source bounds every shifted primitive surplus

***

## An upper bound retaining the entire content

At a nonzero shift put n=N_j and s=A_j/2^(T+j). Since
`A_j=3^Omega'_j A_0` and `Omega'_j<j log_3(2)+1`,
`|s|<3|S|`. The complete polynomial is exactly

```text
F_j=2^(T+j)[s(Z-z_0)+n].
```

Write its full content as g=2^e h, h odd. The identity
`g | 2^(T+j)n` implies h divides the odd part of n. Directly
subtracting the logarithm of the primitive height from its exact
precision gives

```text
nu-log_2 H
 =v_2(n)+log_2 h-log_2(|s|+|n-z_0 s|)
 <=log_2(|n|/(|s|+|n-z_0 s|)).
```

Since n is a nonzero integer, |n|>=1. If 3z_0|S|<1, the
denominator is at least `|n|-z_0|s|`, hence at least
`|n|(1-3z_0|S|)`. This proves the stated upper bound at every
nonzero shift. No earlier zeros are used. It is an actual upper
bound, unlike a lower bound obtained from a triangle estimate for
height. It includes both odd and even content.

## Long matching clocks have nearby sources

Assume finite deposits. Put rho=log_3 2,
`b_t=O'_t-t rho+beta`, and `delta_K=beta-Q_K`.
For t>=K, `0<=b_t<1+delta_K`, and

```text
O'_(t+s)-O'_t=ceil(s rho-b_t+delta_(t+s)).
```

If two length-l count profiles agree at starts at least K, then
`|b_t-b_u|<=delta_K+G_l`. Otherwise, after allowing delta_K
for both one-sided perturbations, the open interval between their
thresholds has length greater than G_l. A point s rho modulo one,
0<=s<=l, lies strictly inside it (using its integer translate).
The two ceiling values then differ, a contradiction. Strict interior
points handle the possible equality endpoints.

For profiles agreeing for m increments, move both starts forward by
k=floor(m/2). Their b difference does not change, and both new
starts are at least k. Apply the preceding estimate to their last
l=m-k increments. Since
`log_3(alpha_t/alpha_u)=b_t-b_u`, this proves the bound in the
statement. Irrational rotation density and compactness give G_l->0,
and finite deposits give delta_k->0. All alpha_t<3, so their
absolute difference also tends uniformly to zero.

## The precise repetition obstruction

The normalized values and digits have finite alphabets. Any infinite
allowed set therefore contains two identical windows of every fixed
length. Their coefficients (1,-1) give N_s=0 through that length.
Their source `S=alpha_t-alpha_u` is nonzero for distinct times:
an equality would make a nontrivial power of two equal a power of
three. It tends to zero as the common length grows. The first part
then bounds surplus at every nonzero shifted image by a quantity
tending to zero. Under divergence, L4358's aperiodicity and the
elementary recurrence argument give cofinally many such images.

Multiplying the whole coefficient vector changes only content.
For a common-clock group with coefficient sum zero, the same
obstruction applies whenever coefficient l1 norm times the clock
matching error tends to zero. Growing non-scalar coefficients can
lie outside this condition. Their primitive height remains open;
the proposition does not close the weighted completion method.
