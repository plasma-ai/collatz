---
name: theory/g1_tower/L3595_positive_zero_center_cost/_proof
desc: Zero-center positive moment auxiliaries retain a full ternary denominator and lose gain on tending gap-one sources.
tags: []
sources: []
created: 2026-10-27T08:16:24Z
updated: 2026-10-27T08:16:24Z
---

# theory/g1_tower/L3595_positive_zero_center_cost/_proof

Let 0<=s_0<s_1<... and 0<=e_0<=e_1<=... be integers. Write
t_i=(2/3)^s_i, w_i=2^e_i t_i, and Y=-sum_(i>=0)w_i in Z_2.
The series converges since e_i+s_i tends to infinity. Fix n>=1,
L>=n+1. Let mu_h=sum_(i<L)w_i t_i^h, A=(mu_(j+k))_(0<=j,k<=n),
and B=(mu_(j+k+2))_(0<=j,k<n). Both matrices are positive definite
by the Vandermonde representation and the distinct positive nodes.

Set F=mu_0 and r=F-det(A)/det(B). The Schur complement, or weighted
least squares with span {t,...,t^n}, gives 0<r<F. Write r=a/b reduced,
a>=0,b>0, and set P(Z)=bZ+a.

Cauchy--Binet expands det(A) into sums over n+1 indices, with each term
the product of the selected weights and the squared Vandermonde. For
i<j, v2(t_i-t_j)=s_i and v3(t_i-t_j)=-s_j. At 2 the unique least
term uses indices 0,...,n; for det(B) it uses 0,...,n-1. Strict
increase of the s_i and nondecrease of the e_i make every other term
strictly more divisible by 2. Their values are respectively

    sum_(i=0..n) [e_i+(2(n-i)+1)s_i],
    sum_(i=0..n-1) [e_i+(2(n-i)+1)s_i].

Thus R=det(A)/det(B) has v2(R)=e_n+s_n. The full source tail gives
v2(Y+F)=e_L+s_L>e_n+s_n, since its first term is uniquely least.
Consequently v2(Y+r)=e_n+s_n. Both F and R are 2-integral, so b is
odd and v2(P(Y))=e_n+s_n.

At 3 the weights have valuation -s_i. The unique least subsets are
the last n+1 and last n indices. Subtracting their valuations gives
v3(R)=-s_(L-n-1), while v3(F)=-s_(L-1). These orders differ,
because n>=1, and hence v3(r)=-s_(L-1). The reduced denominator b
contains 3^s_(L-1). Therefore

    log2(2^(e_n+s_n)/(a+b))
      <=e_n+s_n-(log2 3)s_(L-1)
      <=e_n-(log2 3-1)s_n.

If e_n=e_0+n and s_(n+1)-s_n tends to infinity, then s_n/n tends
to infinity, so the gain tends to zero, uniformly over L>=n+1.
This covers the tending gap-one sources. Coefficients divisible by
3, nonzero centers and arbitrary rational functionals are outside this
statement. No positive integer realizing the infinite source is asserted.
