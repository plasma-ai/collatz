---
name: theory/g2_divergence/L4788_unbounded_balanced_orders/_proof
title: "Unbounded balanced orders for a nonrational series: proof"
desc: "Complete author argument with its scope and coefficient costs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Unbounded balanced orders for a nonrational series: proof

***

The module theorem [[theory/g2_divergence/L4787_polynomial_approximation_module/_index|L4787]]
supplies the reduced-basis argument. Its rational-polynomial part also
applies to a rational truncation F_m: start with (X^m,0),(F_m,1),
whose determinant is X^m, and cancel leading terms over Q until the
two rows have distinct leading positions. Each cancellation decreases
twice the row degree plus its leading position. Distinct leading
positions give independent leading coefficient vectors, so the two
degrees sum to m and polynomial combinations have predictable degree.
No integer-coefficient assertion from L4787 is needed for this extension.
These are the only module properties used below.
The degree of a pair is the maximum of its coordinate degrees.

Take its lower-degree row V=(A,B), of degree ell<=m/2. Nonrationality
of F implies that the error BF-A is nonzero: if B=0 this is immediate,
and otherwise an identically zero error would express F=A/B.
Thus h is finite and h>=m>=2ell.

Every common divisor of A and B divides the determinant X^m. Consequently
V=X^s V_0 up to a nonzero rational scalar, where V_0=(A_0,B_0) has
coprime polynomial coordinates. Its degree is ell_0=ell-s and its error
order is h_0=h-s. Put D=h-ell and n=2D. The inequality h>=2ell gives
n>=h>=m.

Suppose R=(A',B') is a nonzero row of degree e<D at order n. The identity

    det(V_0,R)=B_0(B'F-A')-B'(B_0F-A_0)

shows that this determinant has order at least h_0, since n>=h_0.
Its degree is at most ell_0+e<h_0, so it is zero. Coprimality of the
coordinates of V_0 now implies R=P V_0 with P in Q[X]. This also
covers a zero coordinate of V_0, because its other coordinate is then
a nonzero constant.

The error of R is P(B_0F-A_0), so ord_X(P)>=n-h_0. Hence

    deg R >= ell_0+n-h_0 = n+ell-h = D,

a contradiction. Every nonzero order-n row therefore has degree at least
D. The two reduced degrees sum to n=2D, forcing both to be D. Their
determinant at any nonzero rational x is a nonzero constant times x^n.
Since n>=m for each m, the balanced orders are unbounded.

For application to an infinite positive macro future, take a>b=2^t,
a odd, A_0,M positive integers, and a binary series F. An ordinary
integer recurrence gives F(b/a)=-A_0/M in Q_2. If F were rational,
its real series converges at 0<b/a<1 to a nonnegative number. Its
reduced rational denominator has no zero there: bounded coefficients
make F analytic throughout the real interval (indeed the complex unit
disc). Evaluating the same formal rational identity in Q_2 gives the
negative number -A_0/M, a contradiction. Thus this application is
nonrational and the theorem applies.

Rational codes remain outside the theorem. The repeated word 000101100
has an exact rational relation and lower-row error h=infinity.
Long rational-looking prefixes of nonrational codes cause no exception
to unbounded balance, but can make h and n-m large. The result therefore
does not supply a finite first-boundary lifetime bound. Clearing rational
row denominators also leaves all coefficient costs to be paid.
