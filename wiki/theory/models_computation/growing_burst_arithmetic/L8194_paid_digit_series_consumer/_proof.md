---
name: theory/models_computation/growing_burst_arithmetic/L8194_paid_digit_series_consumer/_proof
title: "Proof of L8194"
desc: "Finite recurrence identities establish the integer, its exact source evaluation, the divisibility and the two size bounds."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T08:30:00Z
---

# Proof of L8194

Write lambda=Q/P. Iterating the recurrence gives, for 0<=l<=J,

    lambda^l y_l=y_0+(R/P)sum_(j<l)epsilon_j lambda^j.

In particular C_J=y_0+(R/P)f_J(lambda), so y_0<=C_J<y_0+1.
Define X=-P y_0 A(lambda)/R-B(lambda). Since A and B have integral
coefficients and degree at most N, I=R P^N X is an ordinary integer.

## Divisibility

The polynomial A f_J-B has no term of degree below M. Also

    X=(A f_J-B)(lambda)-(P/R)A(lambda)lambda^J y_J.

In the rationals with odd denominator, the first term is divisible by
Q^M; the second is divisible by Q^J and J>=M. The factors P and R
are odd. Thus the ordinary integer I is divisible by Q^M.

An exact alternative normalization follows by applying the recurrence
identity with l=N+1-i, multiplying it by a_i lambda^i, and summing i:

    lambda^(N+1)sum_(i=0)^N a_i y_(N+1-i)
      =y_0 A(lambda)+(R/P)B(lambda).

Multiplication by -P^(N+1) proves

    I=-Q^(N+1)sum_(i=0)^N a_i y_(N+1-i).

Both computations use the same source values. Replacing them by new
realizers in different windows would not give this statement.

## The price and the real tail

Since 1/(1-lambda)=P/R, the coefficient height H gives

    |A(lambda)| <= H P/R,
    |B(lambda)| <= (N+1)H P/R.

Consequently

    |I| <= P^N H(P/R)(P y_0+R(N+1)).

If the stated strict price condition holds, I is a multiple of Q^M
of absolute value less than Q^M, hence I=X=0. The same displayed
expression for X now gives

    (P/R)C_J A(lambda)=(A f_J-B)(lambda).

Every coefficient of A f_J has absolute value at most (N+1)H. Its
remaining terms start at M, so the absolute value on the right is at
most (N+1)H lambda^M/(1-lambda). Divide by (P/R)C_J, which is
positive, to obtain the claimed real evaluation bound.

The proof is a consumer of an affordable row. It asserts neither that
such a row exists nor that a short-vector theorem gives a useful row.
The [[theory/models_computation/growing_burst_arithmetic/L8193_binary_toeplitz_height_obstruction/_index|Toeplitz height obstruction]]
also prevents replacing that missing input by a uniform short-basis
assertion.
