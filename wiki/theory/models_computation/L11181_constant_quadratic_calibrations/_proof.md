---
name: theory/models_computation/L11181_constant_quadratic_calibrations/_proof
title: "Proof of the two constant-tape calibrations"
desc: "A polynomial of q-shift roots cancels initial tails, while a unique valuation minimum and a positive fully paid margin exclude rational values."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof of the two constant-tape calibrations

***

First take epsilon identically zero. Write

```text
S=sum_(k>=0)q^C(k)sum_(s<m)c_s*z_s^k, C(k)=binom(k,2),
H_j=sum_(k<j)q^C(k)sum_s c_s*z_s^k, T_j=S-H_j.
```

For the reset series, m=1, q=2/3, c_0=1 and z_0=2(2/3)^7.
For the second series, m=2 and the coefficients are exactly those
in the statement. In either case q=2^v/b with b an odd power of 3,
and put h=log_2 b. For n>=1, d=mn, and J>=0 define

```text
P(X)=product_(s<m,0<=i<n)(X-(z_s/z_0)q^i)=sum_(j=0..d)nu_j X^j,
mu_j=nu_j*q^(-C(j)-Jj)*z_0^(-j),
U=sum_j mu_j, V=sum_j mu_j*H_(J+j), Lambda=S*U-V.
```

Exact reindexing gives

```text
Lambda=sum_(t>=0)q^C(J+t)
                 sum_s c_s*z_s^(J+t)*P((z_s/z_0)q^t). (1)
```

The terms t<n vanish. For the reset, every factor in P(q^t), t>=n,
has the valuation of its root; the first remaining term in (1) is
the unique minimum. For the second source, v2(z_1/z_0)=5 and
v2(q)=10. For t>=n, the smallest argument valuation is 10n,
strictly larger than the largest root valuation 10(n-1)+5.
Thus both evaluations P((z_s/z_0)q^t) have valuation
20C(n)+5n. The s=1 term has valuation 5(J+t)+28 above s=0.
Increasing t strictly raises the remaining valuation. Therefore
Lambda is nonzero and

```text
v2(Lambda)=v*C(J+n)+m*v*C(n)+O(n+J),                (2)
```

with explicit linear contributions from the fixed z_s and c_s.

## Complete price under a fixed rational source

Assume S is rational. The product defining P has total coefficient
norm bounded by the convergent product of 1+|z_s/z_0|q^i over all
s and i>=0. All real heads are bounded. Consequently

```text
log_2|Lambda| <= (h-v)(C(d)+Jd)+O_S(n+J+1).          (3)
```

Here the real absolute value is that of the rational expression
S*U-V under the hypothesis, not the real sum of the infinite series.
The odd denominator of this expression divides

```text
b^(m*C(n)+C(J))*C0^(n+J+1)*D_S,                    (4)
```

for a fixed integer C0 and the odd denominator D_S of S. To verify
(4), clear all root denominators in P, costing b^(m*C(n)) times
a fixed exponential factor. For a head term with k<J+j, the
b-numerator in q^(-C(j)-Jj) cancels its quadratic denominator:
C(J+j-1)-C(j)-Jj=C(J)-J-j+1<=C(J). All remaining z, r and fixed
coefficient denominators cost at most a fixed exponential in n+J.
This also includes primes other than 3. The U term has no larger
odd denominator bound.

Clear the entire denominator of Lambda. Its power of two contributes
equally to its valuation and to the logarithm of its real absolute
value. Dividing primitive content in a source pair cancels the binary
part from the margin and can only improve it through the odd part.
Thus (2)-(4) give, for J=beta*n+O(1), the quadratic margin coefficient

```text
(h/2)[1-(m^2+m+1)u+2(lambda-mu)beta-u*beta^2],
lambda=v/h, u=1-lambda.                              (5)
```

For reset choose beta=3/4. Positivity of (5) is equivalent to
log_2(3)<21/13, certified by 3^13<2^21. For the two-exponential
source choose beta=7/4. Positivity is equivalent to
2056log_2(3)<3290, which follows from 3^17<2^27 and
2056*27<3290*17. The linear errors and fixed rational-source cost
are eventually smaller than this strictly positive quadratic term.
This gives a nonzero integer smaller in absolute value than its
power-of-two divisor, a contradiction.

If epsilon is identically one, r^E_k=r^(k+1) simply scales all z_s
by r and all c_s by r. If epsilon is constant after a fixed prefix,
remove that rational prefix and reindex its remaining tail. This
scales the z_s by a common fixed power of q and possibly r, and
scales their coefficients by fixed nonzero rational factors. The
ratios z_1/z_0 and their binary valuation difference are unchanged.
The first-term argument applies for sufficiently large J; fixed
changes add only O(n+J) to (2)-(4). Irrationality of this tail
proves irrationality of the original series.

## Necessary restriction

Counting exponential components alone is insufficient. At q=8/9,
z=2/3 the two-component series telescopes:

```text
sum_(k>=0)q^C(k)z^k(1-z*q^k)=1,
Theta(q,z)-z*Theta(q,qz)=1.
```

All real deposits are positive. The partial sum through k=N-1 is
1-q^C(N)z^N, so the identity holds in Q_2 as well as in the real
completion. Its two geometric components resonate under the q-shift.
The unique-minimum test in (1), rather than component count or
positivity alone, excludes this failure for the two stated sources.
