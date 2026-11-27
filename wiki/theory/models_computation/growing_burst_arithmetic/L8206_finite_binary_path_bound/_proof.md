---
name: theory/models_computation/growing_burst_arithmetic/L8206_finite_binary_path_bound/_proof
title: "A finite Hadamard exclusion for binary carry paths"
desc: "The proof at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# A finite Hadamard exclusion for binary carry paths

***

Put R=p-q. The affine recurrence gives y_j+1<=r^j(y_0+1), and y_j>=r^j y_0. The function H bounds every determinant of a t by t binary matrix: border it by a row and column of ones, convert the remaining entries to signs, and use the Euclidean Hadamard bound in dimension t+1. H(0)=1, and H is nondecreasing at nonnegative integers.

Fix N in the assumed interval, put L=N-1, and form the L by N+1 matrix with entries epsilon_(k-i), k=N+1,...,2N-1 and i=0,...,N. If its rank is rho, select rho independent rows and pivot columns. Each free column gives a Cramer kernel row with its free coordinate equal to the pivot determinant and its pivot coordinates equal, up to sign, to replacement determinants. These rows solve every equation because the selected rows span the row space. They span the rational kernel and have height at most H(rho)<=H(L). Rank zero uses the coordinate vectors.

For a kernel row define z_k=sum a_i y_(k-i). Its L homogeneous transitions imply

    q^L divides z_(N+1).

For each Cramer row the first hypothesis bounds its absolute value by

    |z_(N+1)| <= H(N-1) sum_(j=1)^(N+1)y_j
                 < H(N-1) B sum_(j=1)^(N+1)r^j < q^(N-1).

It is therefore zero on the whole rational kernel. Row-space duality gives a polynomial F_N of degree at most N-2 such that

    y_j=F_N(S)epsilon_j, 1<=j<=N+1,

where S shifts the index forward. Choose the row-space solution by keeping only independent rows of the binary matrix and solving on a nonsingular column submatrix; this fixes the Cramer solution bounded below. Applying qS-p gives the nonzero polynomial

    P_N(X)=(qX-p)F_N(X)-R,
    P_N(S)epsilon_j=0, 1<=j<=N.

Since y_j>0, F_N is nonzero; d_N=deg P_N is between 1 and N-1. The recurrence with polynomial P_N and initial digits epsilon_1,...,epsilon_(d_N) defines a rational generating function and agrees with the given digits through N+d_N. Consecutive scales N,N+1 agree for at least d_N+d_(N+1) digits, since d_(N+1)<=N. Each rational generating function has numerator degree below d_N and denominator degree at most d_N, with nonzero constant denominator. The cross-multiplied numerator of their difference has degree below d_N+d_(N+1), so they coincide. No nonzero constant coefficient of P_N is needed: the leading coefficient suffices for forward extension. All these rational extensions therefore agree.

Write L_0=N_0-1. The relation y_j=F_(N_0)(S)epsilon_j propagates to j=N_s-L_0+1 using P_(N_0) on the intervening digits, which the common extension agrees with. It remains to bound this particular F_(N_0). In the original row-space system select rho' independent columns and the same number of independent rows, where 1<=rho'<=L_0. Cramer's rule, a nonzero integer denominator, and the binary cofactor bound give

    ||F_(N_0)||_1 <= L_0^2 H(L_0-1)y_(N_0+1).

Indeed each of rho' coefficients has at most rho' cofactors, and all initial y entries are at most y_(N_0+1). Since the digits are binary, at j=N_s-L_0+1,

    r^j y_0 <= y_j <= ||F_(N_0)||_1
      <= L_0^2 H(L_0-1) r^(N_0+1)(y_0+1)
      <= 2 L_0^2 H(L_0-1) r^(N_0+1)y_0.

This contradicts the second hypothesis. The last required state in the original conductor argument is y_(2N_s), so the claimed length is 2N_s transitions.

## Exact endpoint certificates

Enlarge the geometric sum to p^(N+2)/[(p-q)q^(N+1)]. The logarithm of the first resulting inequality has second derivative 1/(2N)>0. Thus it suffices to check the endpoints N_0,N_s. Squaring gives the exact comparisons

    N^N B^2 p^(2N+4) < 4^(N-1)(p-q)^2 q^(4N),
    p^(2e)4^(L_0-1)>4 L_0^(L_0+4) q^(2e),
    e=N_s-2N_0+1.

The finite certificates in the linked evidence use these integer comparisons, not floating root searches. They do not establish hypotheses for arbitrary B or exclude an infinite path from every source.
