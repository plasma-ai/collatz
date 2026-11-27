---
name: theory/models_computation/L11179_rectangular_weighted_height/_proof
title: "Proof of the rectangular height bound"
desc: "Integral minors, full determinantal content and weighted kernel covolume yield the uniform quadratic bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the rectangular height bound

***

Put a=2^10, b=3^8 and D=3^(30(J+n+d)+J+n+d+15).
The exact h-valuations in
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178]]
show that every D*h_(J+t+j) is an integer. The integer matrix

```text
C_(t,j)=a^(tj)b^(t(d-j))D*h_(J+t+j)
```

has the same rational kernel as A and rank n. Every maximal minor
is divisible by (ab)^A_n. Indeed, in each permutation product the
sum of t*j is at least A_n, as is the sum of t*(d-j). The first
minimum is attained on the n leftmost columns in reverse order; the
second is attained on the n rightmost columns in increasing order.
All remaining factors are integers. Thus the full gcd g_C of maximal
minors has this divisor, irrespective of any extra prime content.

The real absolute value of each maximal minor is at most

```text
n! * exp(O(n(J+n+d))) * b^(d*binom(n,2)) * q^A_n.
```

Each of its n! products has this bound: D and the fixed exponential
factors in h cost O(J+n+d) per factor; the q exponent is at least
A_n and 0<q<1. Constants are independent of the tape because
0<=E_k<=k+1.

For a full-row-rank integral matrix, the saturated integer kernel has
weighted covolume

```text
det(W Gamma)=(product_j W_j)
    *sqrt(det(C W^(-2) C^T))/g_C.                    (1)
```

One proof takes the primitive exterior coordinate vector of the kernel:
its complementary coordinates are the maximal minors divided by their
gcd. Diagonal scaling multiplies a kernel coordinate by the product
of its column weights. Squaring its Euclidean norm and using the
complementary column sets gives (1), equivalently Cauchy--Binet.
Thus no unsaturated row-kernel index has been omitted.

The weights increase with j. Every product of n selected weights is
at least product_(j=0..n-1)W_j. Applying the minor bound and its
full content divisor to (1) gives

```text
log_2 det(W Gamma)
 <= h[d*binom(n,2)-2A_n]
    +(h-10)sum_(j=n..d)(binom(j,2)+Jj)
    +O(n(J+n+d)+n log(n+1)).                         (2)
```

In particular q^A_n/(ab)^A_n=b^(-2A_n). The number of minors
contributes at most O(n log(n+d+1)), absorbed in the error displayed.
Minkowski's convex-body theorem in the k-dimensional kernel span gives
a nonzero vector with Euclidean norm at most O(sqrt(k)) times the
k-th root of (1). Dividing the cubic leading terms of (2) by
k=(c-1)n+O(1) gives the stated H(c,beta). Bounded rounding errors
and the determinant error give O(n+log(n+1)).

## Why the same price can be entirely zero

Append the rational rows U and V after clearing each row completely.
Keep only independent added rows, of which there are at most two.
Their entries after dividing by the corresponding W_j have
logarithmic absolute size O(n^2): binary clearing costs O(n^2), the
odd head denominator costs O(n^2), and real heads are uniformly
bounded. All constants remain tape-uniform.

Expand each augmented maximal minor along these added rows. Every
term contains an old n-minor, so the old divisor (ab)^A_n still
divides all augmented minors. The logarithmic real bound grows only
by O(n^2). Applying (1) to the augmented matrix and using the least
product of its column weights changes the logarithmic covolume bound
by O(n^2). The kernel dimension decreases by at most two. For
sufficiently large n it is still positive. Dividing a cubic bound
by k or k-2 changes its quadratic leading term only by O(n).
Minkowski therefore supplies a nonzero exact U=V=0 vector at the
same leading H(c,beta)n^2 price.

Such a vector has Lambda=0 and a zero original affine pair. It cannot
be made primitive by dividing a nonzero content. The height theorem
does not assert otherwise.
