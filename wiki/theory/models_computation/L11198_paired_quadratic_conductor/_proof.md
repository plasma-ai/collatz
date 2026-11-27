---
name: theory/models_computation/L11198_paired_quadratic_conductor/_proof
title: "Proof of the complete paired source arithmetic"
desc: "Exact Thue decimation gives two different local dominant halves and strict determinant assignment minima."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the complete paired source arithmetic

***

Use the [statement's conventions](_index.md), and write C(k)=binom(k,2).
The Thue recursions epsilon_(2k)=epsilon_k and
epsilon_(2k+1)=1-epsilon_k imply

```text
E_(2k)=k+epsilon_k,  E_(2k+1)=k+1,
q^C(2k)=Q^C(k)q^k,
q^C(2k+1)=Q^C(k)q^(3k).
```

Since r^epsilon_k=(5+zeta_k)/6, substitution in the complete deposits
proves both formulas for g and b. The second-order recurrence for b
follows from its two exponential components.

## Exact local valuations

The individual deposit valuations in L11178 give

```text
v2(f_(2k+1))-v2(f_(2k))=20k+39-epsilon_k>0,
v3(f_(2k))-v3(f_(2k+1))=16k+31-epsilon_k>0.
```

Thus the even half uniquely dominates at 2 and the odd half uniquely
dominates at 3. Dividing by Q^C(k) yields

```text
v2(g_k)=87k+epsilon_k,  v3(g_k)=-85k-46.          (1)
```

All coefficient denominators remain supported at 2 and 3. The factor
5 in the displayed original c_i cancels in each full original deposit
as proved in L11178; it is not discarded component by component.

## Binary kernel and tail

The binary costs of A_(tj)=Q^(tj)g_(J+t+j) are
40tj+87(J+t+j)+epsilon_(J+t+j). For row and column gaps u,v>0,
the bilinear mixed difference is 40uv and the bit contribution has
absolute value at most 2. Thus the reversing assignment is the unique
minimum in every square minor on distinct ordered rows and columns.
Every such minor is nonzero. The leftmost n columns minimize n-minors;
Cramer's rule gives a local Z_2-kernel basis

```text
w^(j)=e_j-(A_left^(-1) A_j in columns 0,...,n-1), n<=j<=d.
```

The rational kernel intersected with Z^(d+1) is saturated. Its tensor
with Z_2 is the displayed local kernel, so the ideal of its n-th
integer coordinates is odd. Its rank is d+1-n.

Reindex the complete grouped tails using increasing binary valuations:

```text
SU'-V'=sum_(t>=n) Q^C(J+t) A_t lambda.
```

For w^(j), the row value is the Schur determinant on rows 0,...,n-1,t
and columns 0,...,n-1,j divided by the left n-minor. At t=n,
subtracting the reversing n-minor valuation from the (n+1)-minor gives

```text
v2(Q^C(J+n) A_n w^(j))
  =nu'+87(j-n)+epsilon_(J+j)-epsilon_(J+n).        (2)
```

Indeed the n reversed old entries all have index J+n-1; the extended
assignment has one index J+j and n indices J+n, and the product-cost
difference is 40C(n). Advancing t increases the tail valuation by at
least 40(J+t)+86. The t=n term is therefore the unique minimum.
For j>n the extra cost in (2) is at least 86. A general integral vector
is locally sum_(j>=n) lambda_j w^(j), giving exactly the asserted
odd/even criterion for the valuation.

In U'(w^(j)), the free j term uniquely has the smallest binary
valuation: its coefficient is one, the pivot coefficients are integral,
and the weights decrease with j. The sole equal-weight boundary is
J=0,n=j=1; the pivot correction there has positive valuation by (1).
The exact first-coordinate denominator is 2^D2'. The identity

```text
35U'+cV'=-xi*(27U')-c*(SU'-V')
```

shows that the second coordinate has no worse binary denominator.

## Ternary denominator and rank

At 3 the costs are -32tj-85(J+t+j)-46. The aligned assignment is
the unique minimum, and the rightmost n columns minimize all n-minors.
Let m=d-n>=1. The local free columns are 0,...,m. A Cramer correction
from free column j to a pivot column k>j has valuation at least
85(k-j): sort the replaced columns, and the product term only adds
nonnegative valuation to this linear-column cost.

For J+j>=1 the last original deposit in H_(2(J+j)) dominates at 3.
Using E_(2s-1)=s gives

```text
v3(W'_j H_(2(J+j)))=-32C(J)-53(J+j-1)-46.        (3)
```

A move j to k lowers (3) by 53(k-j), which is smaller than the
85(k-j) correction cost. Hence corrections cannot cancel the free
contribution. The same argument gives v3(U')=32[C(j)+Jj] on the
free-j basis. If J=j=0 the free head is zero; its correction terms
have higher valuation than the head at free column m, so this case
does not change the minimum.

The minimum valuation of 27U' is 3, attained at free column 0. The
minimum valuation of 35U'+cV' is -D3', attained at free column m;
the c factor contributes -7 to (3). Thus 3^D3' is the exact ternary
denominator. The determinant on free columns 0 and m has a unique
minimum term of valuation 3-D3': column 0 minimizes the first
coordinate and column m minimizes the second. The competing product
is strictly larger, even when C(0)+J*0=C(1)+J*1=0.
This proves rational image rank two.

There are no other denominator primes, so the entire common denominator
is exactly 2^D2'3^D3'. Individual pairs may have smaller denominators
and nontrivial content; both must be computed before using their price.
