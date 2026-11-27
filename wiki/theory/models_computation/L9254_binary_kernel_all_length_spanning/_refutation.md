---
name: theory/models_computation/L9254_binary_kernel_all_length_spanning/_refutation
title: "All-length small spanning sets for binary kernels \u2014 argument"
desc: "A periodic prefix with a terminal defect refutes the all-length exponential spanning bound."
tags: []
sources: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# All-length small spanning sets for binary kernels — argument

Random and standard morphic words were a poor stress test for the last
successive minimum. Use a binary period a_0,...,a_(m-1), repeat it through
index 3m-1, and flip only eps_(3m). Let A be the (m-1) by m matrix

~~~text
A[j-1,i]=a_((i+j) mod m)-a_i.
~~~

All columns of M are periodic columns of A except the final column, which
has an additional +/-1 in row m-1. Put f(X)=sum a_i X^i and
Phi(X)=1+...+X^(m-1). When gcd(f,Phi)=1, A has rank m-1 and kernel
spanned by the all-ones vector. In Q[X]/(Phi), solve

~~~text
f(X) y(X) = X^(m-1) mod Phi,       deg y<=m-2.
~~~

Reverse cyclic coordinates to interpret y as a solution of A y=e_(m-1).
Let D be the lcm of its reduced coefficient denominators. This gauge is
obtained by making the omitted coordinate zero; subtracting any integer
multiple of the all-ones vector preserves integrality. Therefore D is the
exact order of e_(m-1) modulo the integer column lattice of A.

For every integer gamma in ker M, aggregate its coordinates modulo m. The
resulting A equation has right side +/-gamma_(2m+1)e_(m-1). Thus

~~~text
D divides gamma_(2m+1).
~~~

The last coordinate is not identically zero on the rational kernel, since A
is surjective over Q. Every rational spanning set therefore has a vector
of l1 norm at least D. This is an exact lower bound, not the norm of a
possibly badly reduced basis.

For the retained word generated with period m=9371, seed 10144, the exact
Bezout identity and denominator computation give

~~~text
log(D)/m = 3.600494623159724...,
D*243^(2m) > 128^(3m).
~~~

The complete 9371-bit period and the exact D are retained in
evidence/assets/periodic_defect.json. The strict integer comparison is the certificate;
the logarithm is explanatory. Intermediate rates were 1.3992 at m=127,
2.1595 at 509, 2.8207 at 2039, 3.1702 at 4093, and 3.5150 at 8191.

This **refutes the all-length estimate** with base 128^3/243^2. It does not
refute the eventual spanning hypothesis BHS, with "all sufficiently large m": no arbitrarily large family of
violations, or one fixed tape with infinitely many violations, has been
proved. Neither may be inferred from the observed increasing rates.

The rational kernel has a simple description on this family. The m+2 shifts X^k U, 0<=k<=m+1, of
U=1+...+X^(m-1) are independent kernel vectors of norm m. They span exactly
the last-coordinate-zero part. A complementary integer vector must have
norm at least D. Polynomial generation of the rational kernel therefore
does not control the arithmetic denominator of its last direction.
**Repair that survives this obstruction.** U itself, or 1-X^m, is a useful
short relation. For 1-X^m, H=2 and
106|1-rho^m|>2 rho^(-m). Thus the expensive last spanning direction is not
needed for the original selection consumer. The first test distinguishes
full spanning from selecting a direction; it does not refute the latter.

For clarity, the reversal in the quotient computation is y_i=z_((-i) mod m),
where z is the coefficient vector of the reduced polynomial solution and
z_(m-1)=0. In the cyclic quotient modulo X^m-1, the coefficients of fz
differ from those of X^(m-1) by a constant vector. Subtracting coefficient
zero from coefficient j therefore gives (Ay)_(j-1)=1 when j=m-1 and 0
otherwise. Invertibility modulo Phi gives ker A=Q(1,...,1). The zero
coordinate is y_1, so an integral solution of A w=t e_(m-1) differs from
t y by an *integer* multiple of the all-ones vector. This proves that the
lcm of the reduced denominators is exactly the order asserted above.

The computation uses the retained period as its input and recomputes the
Bezout identity and denominator. No LLL output is used as a lower bound.
This is a binary-word obstruction, with no claim of an infinite positive
integer realization and no claim against an eventual spanning estimate.
