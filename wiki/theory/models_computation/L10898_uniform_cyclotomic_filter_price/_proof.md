---
name: theory/models_computation/L10898_uniform_cyclotomic_filter_price/_proof
title: "Uniform price for growing cyclotomic filters: proof"
desc: "Distinct cyclotomic factors have subexponential coefficient price and an explicit positive-source evaluation bound."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-28T22:54:28Z
---

# Uniform price for growing cyclotomic filters: proof

***

Use the statement's P, h, k, H and lambda, with natural logarithms.
The case k=0 is P=X^h and is immediate. For k>0 and 0<r<1 define `M(r)=product_(d>=1)(1-r^d)^(-1)`. In the absolutely
summable power-series algebra with norm `sum |c_i|r^i`, cyclotomic
factorization gives

    X^phi(n) Phi_n(1/X)=product_(d|n)(1-X^d)^mu(n/d).

Each positive factor has norm `1+r^d <= (1-r^d)^(-1)`, and each inverse
factor has norm `(1-r^d)^(-1)`. Therefore the reversed polynomial has
norm at most M(r), and its positive real value at r is at least 1/M(r).
This estimate is uniform in the index n.

For r=exp(-theta), expand the logarithm and interchange nonnegative sums:

    log M(r)=sum_(j>=1) 1/[j(exp(j theta)-1)]
            <= (1/theta)sum_(j>=1)1/j^2 <= 2/theta.

Multiplying k distinct factors and including X^a yields

    H <= exp(theta h + 2k/theta).

Choose `theta=sqrt(2k/h)` to prove the coefficient bound. For the weighted bounds take
`theta=log lambda` in the reversed-polynomial norm and real-value bounds.

Finally, `phi(n)>=sqrt(n/2)`: in `phi(n)^2/n`, the only prime-power
factor below one is 1/2 from 2^1, and every odd-prime factor is greater
than one. Ordering k distinct indices gives

    h >= sum_(j=1)^k sqrt(j/2) >= (sqrt(2)/3) k^(3/2),

which implies k<=2h^(2/3) and log H<=4h^(5/6). This proves
all claims without an external height theorem.

## Reversed evaluation

Let `A(X)=X^h P(1/X)`. Its nominal degree may be less than h when a>0,
but `||A||_1=H` and

    log[lambda^(N+1)|A(1/lambda)|/H]
       >= (N+1)log lambda - 2k/log lambda - 2sqrt(2kh).      (CF3)

For h=O(N), the last two terms are o(N). This proves the displayed
strict inequality lambda^(N+1)|A(1/lambda)|>H for all sufficiently large N,
effectively through the displayed expression, for every fixed lambda>1. It proves
subexponential coefficient height in the growing degree. It does not prove
that such a polynomial belongs to the required kernel on a given tape.

## Ordinary-source consumer

Suppose the same positive ordinary y0 supplies integral endpoints of

    q y_(i+1)=p y_i+(p-q) epsilon_i,

through h+J, with binary digits, and `P(S)epsilon_j=0` for 0<=j<J.
Then `N_j=P(S)y_j` obeys `qN_(j+1)=pN_j`, so `q^J|N_0`.
Extend only the finite digit string by arbitrary binary digits to form a
real tail, not an ordinary orbit. Write

    y_i=beta lambda^i-tau_i, 0<=tau_i<=1, y0<=beta<=y0+1.

The same filter relation gives

    |N_0-beta P(lambda)| <= H lambda^(-J).

Thus N_0>0 whenever

    log y0 +(h+J)log lambda > 2k/log lambda + 2sqrt(2kh).    (CF4)

Once this condition holds, integrality and the weighted norm bound give the actual source price

    log(y0+1) >= J log q - h log lambda - 2k/log lambda.     (CF5)

This is uniform in term count. It never assumes the endpoint is a unit,
replaces the source, or drops a denominator. For GE, y0=115t0-9.
For the other native charts one must insert their stated source scaling,
offset, guards and halting boundary; the abstract recurrence alone is not
that verification.

These inequalities prove a useful branch of the source-height argument. Their required
cyclotomic kernel supplier is an extra, explicit hypothesis. They do not
establish RC, WB, or a universal source exclusion.
