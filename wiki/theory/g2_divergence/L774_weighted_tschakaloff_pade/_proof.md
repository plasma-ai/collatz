---
name: theory/g2_divergence/L774_weighted_tschakaloff_pade/_proof
title: Proof of the weighted Padé package
desc: |
  A finite q-binomial identity gives the order and exact remainder;
  polynomial degree accounting clears every denominator, and a
  positive quadratic valuation margin excludes rational values.
tags: []
sources: []
created: 2026-10-20T19:40:53Z
updated: 2026-10-20T19:40:53Z
---

# Proof of the weighted Padé package

***

Use the notation of the
[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|claim]].
All norms of finite rational polynomials in this proof are real
coefficient norms. All valuations and evaluations of infinite series
are in `Q_2`, with `v_2(2)=1`. These two evaluations of an infinite
series are never identified.

## The finite identity and order

Write `(v;q)_n=product_{i=0}^{n-1}(1-q^i v)`. The Gaussian binomials
are integer polynomials in `q`, of degree `k(n-k)`, with constant term
one for `0<=k<=n`. These facts follow by induction from

```text
[n;k]_q=[n-1;k]_q+q^(n-k)[n-1;k-1]_q,
[0;0]_q=1,   [n;k]_q=0 when k<0 or k>n.
```

Expanding the product, or using the same induction, gives

```text
(v;q)_n=sum_{k=0}^n (-1)^k [n;k]_q q^binom(k,2) v^k.
```

For `ell>=n`, all `n+1` coefficients of `Q_n` contribute to the
coefficient `r_ell=[Q_n T_q]_ell`. Since
`binom(ell-k,2)=binom(ell,2)-ell*k+binom(k+1,2)`,

```text
r_ell=q^binom(ell,2) (q^(n+1-ell);q)_n.                 (1)
```

There is a factor `1-q^0` exactly when `n+1<=ell<=2n`.
All other factors are nonzero, since `0<q<1`. Subtracting the
degree-n truncation therefore gives

```text
R_n(Y)=Q_n(Y)T_q(Y)-P_n(Y)
      =sum_{ell>=2n+1} r_ell Y^ell,
r_(2n+1)=(-1)^n q^(n(3n+1)/2) (q;q)_n != 0.            (2)
```

Multiplication by the nonzero `Lambda_n` and substitution `Y=uZ`
preserve this exact formal order.

## Integer polynomials, including the extra denominator

A coefficient of `Q_n(uZ)` has the form
`(-1)^k [n;k]_(x^m) x^(mnk) (2/3)^k x^(pk)`.
Its largest exponent of `x` is

```text
m(2nk-k^2)+pk <= mn^2+pn=D_n.                        (3)
```

For a term contributing to a coefficient of `P_n(uZ)`, write its
indices as `k+j<=n`. Its largest exponent of `x` is

```text
m(2nk-k^2+binom(j,2))+p(k+j) <= D_n.                  (4)
```

Indeed `2nk-k^2=n^2-(n-k)^2`, and
`binom(j,2)<=(n-k)^2` for `0<=j<=n-k`. All the exponents involved
are nonnegative. Since `x=512/729`, multiplication by `729^{D_n}`
clears their denominators. The additional factors `(2/3)^k` in (3)
and `(2/3)^(k+j)` in (4) have denominators dividing `3^n`.
Thus both `Qhat_n` and `Phat_n` belong to `Z[Z]`.

This is direct integral construction. No claim about an integral lift
of a rational or modular kernel is needed. `Lambda_n` is odd.

## Uniform bounds on coefficient norms

We have `0<q<=512/729<5/7` and
`0<u<10/21<1/2`. The elementary inequality
`product_i(1-b_i)>=1-sum_i b_i`, first for finite products and then
by a limit, gives

```text
(q;q)_infinity
  > (2/7)^4 (1-sum_{i>=5}(5/7)^i)
  > (2/7)^4/3 = 16/7203 > 1/512.                    (5)
```

Here the tail sum is `3125/4802<2/3`. The ratio formula

```text
[n;k]_q=product_{i=1}^k (1-q^(n-k+i))/(1-q^i)
```

follows from the same recurrence above. It implies
`0<[n;k]_q<512`, including the boundary cases `k=0,n`.
Discarding factors `q` raised to nonnegative powers now yields

```text
||Q_n(uZ)||_1 <= 512 sum_{k>=0} u^k < 1024,
||P_n(uZ)||_1 <= 512 sum_{k,j>=0} u^(k+j) < 2048.      (6)
```

For `P_n`, the triangle inequality bounds its coefficient norm by
the double sum over `k+j<=n`, before extending to all `k,j>=0`.
Multiplying (6) by `Lambda_n` proves the claimed integer heights.

## Exact evaluated nonvanishing

Put `b=1+9p=v_2(u)`, so `v_2(q)=9m`. In (1), for
`ell>=2n+1`, replace each negative-power factor by
`1-q^(-j)=-q^(-j)(1-q^j)`. The indices `j` run from
`ell-2n` through `ell-n-1`, all positive. The factors `1-q^j`
are 2-adic units. Hence

```text
v_2(r_ell u^ell)
  =9m[binom(ell,2)-n*ell+(3n^2+n)/2]+b*ell.           (7)
```

Its increment from `ell` to `ell+1` is `9m(ell-n)+b>0`.
The valuations tend to infinity. The first term of (2) at `Y=u`
is therefore the unique term of least valuation, and cannot cancel:

```text
v_2(R_n(u))=9mn(3n+1)/2+(1+9p)(2n+1)=V_n.            (8)
```

The odd multiplier `Lambda_n` preserves (8). Also each nonconstant
term of `Q_n(u)` has positive valuation, since Gaussian binomials
are 2-adic integral. Thus `Q_n(u)=1 (mod 2)`, and `Qhat_n(1)` is
odd. The remainder nonvanishing (8), rather than denominator
nonvanishing alone, is what the next step uses.

## The integer contradiction

Suppose `T_q(u)=A/B` with integers `A,B`, `B!=0`. Then

```text
M_n=A Qhat_n(1)-B Phat_n(1)
   =B Lambda_n R_n(u)
```

is a nonzero integer of valuation `v_2(B)+V_n>=V_n`. By (6),

```text
2^V_n <= |M_n| < (1024|A|+2048|B|) Lambda_n.          (9)
```

The exact inequalities `729<2^10` and `3<2^2` give
`log_2 Lambda_n<10D_n+2n`. Direct subtraction gives

```text
V_n-(10D_n+2n)
  =(7m/2)n^2+(9m/2+8p)n+9p+1 -> infinity.            (10)
```

For every fixed `m,p>=1`, (10) contradicts (9) for sufficiently
large `n`. This proves irrationality and completes the package. ∎
