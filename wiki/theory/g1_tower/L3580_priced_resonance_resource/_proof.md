---
name: theory/g1_tower/L3580_priced_resonance_resource/_proof
desc: "Fixed-dimensional source specialization, finiteness, and the two pole asymptotics."
tags: []
sources: []
created: 2026-10-26T16:47:02Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3580_priced_resonance_resource/_proof

***

The source premise is [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984),
Theorem 2, display (14)]], in exactly the fixed-dimensional specialization
also used by L1452. This proof consumes the published theorem directly; its
full published proof is not rederived. No growing-dimension estimate is used.
For a fixed number (two, three, or four below) of nondegenerate integral coordinates and S={infinity,2,3},
T={2}, it gives


```text
v2(sum x_i) <= sum log2 out(x_i)
                +epsilon log2 max_i |x_i|+C_epsilon, (B10)
```

when the maximum dyadic absolute value is one. Here out removes powers of
2 and 3, and the constant also depends on the fixed number of coordinates.
All its applications below explicitly retain the nonsmooth factors.
For integral coordinates, the product over S of the absolute values of each
coordinate equals its positive factor outside 2 and 3. Taking base-two
logarithms of the source inequality gives (B10), after absorbing its positive
constant. Nondegeneracy includes the full sum and all nonempty subsums.


Put alpha=log2(3) and fix kappa>0. For positive odd M, charge the ordinary
size of every positive odd offset c:


```text
Pi_kappa(M)=sup_(a>=0,c>=1 odd)
    [v2(3^a M+c)-log2 c-kappa a].                    (B13)
```

A coefficient less than one in front of log2 c is impossible even at M=1:
a=0,c=2^N-1 makes that proposed potential tend to infinity. At coefficient
one, (B13) is finite for every positive odd M. If c>=3^a M, its score is
at most 1-kappa a. Otherwise (B10) on 3^a M,c gives


```text
score <=(1+epsilon)log2 M
                     -(kappa-epsilon alpha)a+C_epsilon.
```

Choose epsilon<kappa/alpha. Thus the full price repairs finiteness without
a hypothesis on the digits of M.

There is a sharper exact calculation on the rational-limit families.
Fix h>=0 and C>0 odd with 3 not dividing C. Along the positive integer
members M_N=(2^N-C)/3^h,


```text
Pi_kappa(M_N)=N-log2 C-kappa h                       (B14)
```

for all sufficiently large N. No effective threshold is claimed. To prove
this, split a,c into the resonant case c3^h=C3^a and its complement. The
resonant case requires a>=h and c=C3^(a-h), and its score is
N-log2 C-kappa h-(alpha+kappa)(a-h); the maximum is at a=h,c=C.

For a nonresonant pair with c<3^a M_N, apply (B10) to


```text
3^a2^N,       -C3^a,       c3^h.
```

Every subsum is nonzero: the only possible cancellation between opposite
sign terms would be the excluded resonance; the remaining sums and full
sum have positive sign for large N. Their outside product is at most Cc,
the maximum dyadic norm is one, and their ordinary maximum is 3^a2^N.
Their score is therefore at most


```text
epsilon N+(epsilon alpha-kappa)a+C'_epsilon.
```

Choose epsilon<min(1,kappa/alpha). This is eventually below the resonant
score, uniformly over both a and c. Pairs with c>=3^a M_N have score at
most one. This proves (B14), including attainment of the full supremum.

For fixed B>0 odd and h>=0, the positive rational-limit family
M_N=(2^N+B)/3^h instead satisfies


```text
Pi_kappa(M_N)=o(N).                                  (B15)
```

All three coordinates are now positive, so there is no resonance exception.
The same estimate gives Pi<=epsilon N+C'_epsilon for every sufficiently
small epsilon>0; Pi>=1. It is not an irrationality theorem: all M_N here
are ordinary positive integers.

Fix kappa>0. For a positive odd bank M, let c_(a,K) be the least positive
odd integer with v2(3^a M+c_(a,K))=K. Keep the records


```text
(a,K,c_(a,K)),  omega=K-log2 c_(a,K)-kappa a>1.        (B25)
```

This set is finite for each fixed positive integer M. If c>=3^a M then
omega<=1-kappa a, so every kept record has c<3^a M. The two-term estimate
from (B13) bounds a because its coefficient is negative for sufficiently
small epsilon. Then 2^K<=3^a M+c<2*3^a M bounds K. The proof is ineffective
but fixed-dimensional. It does not follow from an exponent cutoff.

The strict positive threshold is essential. With a=0 and c=2^K-M, every
K>log2 M gives omega=-log2(1-M/2^K)>0. Thus retaining all merely positive
scores gives an infinite set even at M=1 and cannot be the finite resource.
