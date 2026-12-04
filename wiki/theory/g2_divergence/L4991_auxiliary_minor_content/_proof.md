---
name: theory/g2_divergence/L4991_auxiliary_minor_content/_proof
title: 'Proof of the three-adic minor divisor'
desc: |
  Convexity and the antitone assignment reduce all determinant terms to finitely many edge assignments.
tags: []
sources: []
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:10:00Z
---

# Proof of the three-adic minor divisor

***

This is the author-recorded proof of [[theory/g2_divergence/L4991_auxiliary_minor_content/_index|L4991]], using
the matrix of [[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_index|L4990]].

For each row the function j |-> E_ij is discretely convex, since successive
increments are j+1-i-epsilon_(m+i-j+1) and their differences lie in {0,1,2}.
Also the mixed second difference is

```text
E_(i+1,j+1)+E_(i,j)-E_(i+1,j)-E_(i,j+1)
    = -1+epsilon_(m+i-j+1)-epsilon_(m+i-j+2) <= 0.
```

Thus for fixed distinct columns, the maximum sum of E entries is attained
by assigning decreasing columns to increasing rows: exchanging two ordered
columns cannot decrease this antitone assignment's sum.

For i=1,...,ell let

```text
j_i(k)=n+1-i if i<=k, and ell-i if i>k,   0<=k<=ell,
M=max_k sum_i E_(i,j_i(k)),
R3=2*(sum_i hi_i-M).
```

This maximum also covers the choice of columns. To see it, write the
decreasing columns as j_i=y_i-i. Their feasible polytope is
n+1>=y_1>=...>=y_ell>=ell. Each summand is convex in y_i, so a maximum
is attained at a vertex, where a first block equals n+1 and the rest
equals ell. These are exactly the ell+1 choices above.

Every determinant term of every ell-column minor has 3-adic valuation at
least R3. Hence if G denotes the gcd of all full row minors,

```text
3^R3 divides G.                                        (4.1)
```

Cancellation can increase the valuation. Equality is not asserted: the
binary-digit-parity profile at n=32 gives R3=3106 but v3(G)=3110.

The leading bound is uniform in epsilon. Its perturbation changes an entry
E_ij by O(n), and a sum of ell such entries by O(n^2). For ell=n/2,
sum hi_i=n^3/8+O(n^2). If t*n columns are chosen from the left edge,
the leading assignment sum divided by n^3 is

```text
-t^2/2+t/8+1/16,  0<=t<=1/2.
```

It is maximized at t=1/8, with value 9/128. Thus

```text
R3=(7/64)n^3+O(n^2).
```

For completeness, the kernel covolume is
sqrt(det(A A^T))/G: the gcd removes the content of the row exterior
product, and its primitive Hodge dual is the exterior product of a basis
of the saturated integer kernel. Their Euclidean norms are equal.
Gram-Schmidt bounds the numerator by the product of row norms. Since
8<9 and sum(hi_i-lo_i)=7n^3/48+O(n^2), (4.1) gives

```text
log2 covol(K) <= (35 log2(3)/192)n^3+O(n^2+n log n).      (4.2)
```

This is a uniform improvement in the volume bound, not the desired bound
on lambda_d. Taking a d-th root controls a volume scale, not all successive
minima. The primitive abstract lattice in Z^(d+1) with basis
e_1,...,e_(d-1),M e_d+e_(d+1) has covolume and last minimum of order
M, and an odd last-coordinate functional; all its other minima are one.
It refutes a generic volume-plus-parity inference. It is not asserted to
be one of the actual Toeplitz kernels.
