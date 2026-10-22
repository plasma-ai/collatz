---
name: theory/g1_tower/L750_primitive_pole_certificate/_proof
desc: |
  A self-contained factor-height estimate, root product bound,
  and common-function dimension argument with explicit contact loss.
tags: []
sources: []
created: 2026-10-20T20:00:29Z
updated: 2026-10-20T20:00:29Z
---

# theory/g1_tower/L750_primitive_pole_certificate/_proof

***

Use the conventions of
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]].

## Factor height and contact

For a nonzero polynomial T with leading coefficient b and roots
rho_i, write

```text
mu(T)=|b| product_i max(1,|rho_i|).
```

Two elementary estimates are

```text
height(T)<=2^(deg T) mu(T),
mu(T)<=sqrt(sum_j |T_j|^2).
```

For the first, expand b product_i(z-rho_i): each coefficient
is a sum of at most 2^(deg T) products, each bounded by mu(T).
For the second, on the unit circle the mean of
log|z-rho| is log max(1,|rho|). To see this when |rho|<1,
expand log(1-rho/z) in its uniformly convergent power series
on circles with |rho| bounded below 1 and integrate its real
part; every nonconstant Fourier term has mean zero.
For |rho|>1 factor out rho and apply the same argument.
The boundary value follows by taking radial limits; the
logarithmic singularity is integrable, as follows from
|1-e^(it)|=2|sin(t/2)| and integrability of log|t| near zero.
Summing over the roots gives the mean-log formula for mu(T).
The inequality between the geometric and quadratic integral
means, followed by the orthogonality of the monomials on
the unit circle, gives the second estimate.

The measure mu is multiplicative, and mu(G)>=1 for a nonzero
integer polynomial G, because its nonzero leading coefficient
has absolute value at least 1. If an integer polynomial T of
degree at most L is divisible by a primitive integer G, its
quotient S is integral. This last assertion is Gauss's lemma:
the product of two primitive integer polynomials is primitive,
as reduction modulo any prime shows; clearing denominators
then proves the assertion. Thus

```text
height(S)<=2^(deg S)mu(S)
         <=2^L mu(T)
         <=2^L sqrt(L+1) height(T).
```

Apply this separately to P and Q; a zero P needs no estimate.
With v=ord_0 G,

```text
QH-P=G(Q_0 H-P_0)
```

shows contact at least M-v for the quotient pair, whose
degree is at most L-deg G. The primitive quotient has
Q_0(0) nonzero: otherwise contact M-v>=M-L>0 would force
P_0(0)=0 as well.

For the relative-width scales, the factor-height multiplier
is exp(O(M)). In the precision-minus-height comparison,
changing contact M to M-v and degree L to L-g adds

```text
g log_2 D-a v
  =v(log_2 D-a)+(g-v)log_2 D >=0
```

before that exp(O(M)) price. Thus the existing
D^(M/4)exp(O(M)) allowance absorbs it. This calculation
does not say the relative inequality survives division.

## Root certificate

Write Q_0(z)=Q_0(0) product_i(1-z/rho_i), where
|rho_i|>=R>q. Weighted coefficient convolution and the
triangle inequality imply

```text
N(Q_0)<=|Q_0(0)| product_i(1+1/(2|rho_i|)),
|Q_0(q)|>=|Q_0(0)| product_i(1-q/|rho_i|).
```

The function (u-q)/(u+1/2) increases for u>q. Dividing
the inequalities gives

```text
|Q_0(q)|/N(Q_0)>=((R-q)/(R+1/2))^s.
```

At R=2/5 and q<1/4 this lower bound is strictly larger
than 6^(-s) when s>0; for s=0 the ratio is 1. Meanwhile

```text
(2q)^K/(1-2q)<2^(1-K).
```

The condition 2^(K-1)>=6^s therefore gives strict relative
escape, including s=0. This proof is an explicit root
product estimate, not an appeal to positivity alone.

## Common-function branch

Retain the hypothesis 1/8<q<1/4.
Let (P_*,Q_*) be a coprime integer representative of the
common rational function, and put
delta=max(deg P_*,deg Q_*). Every pair in the span is
R(P_*,Q_*) for a polynomial R over the real numbers:
the zero determinant and polynomial coprimality give
this assertion by divisibility. Let v be the minimum
order at zero of R among the supplied integer generators.
Linear combinations cannot have smaller order.

The multipliers in the span have degree at most L-delta
and are divisible by z^v. Therefore

```text
t-E <= dimension of the span <= L-delta-v+1,
delta+v <= L+1-t+E = r+E.
```

Choose a supplied pair whose multiplier has order v.
Dividing its primitive gcd yields an integral scalar
multiple of (P_*,Q_*), of height at most
2^L sqrt(L+1) C and contact K=M-v. Its denominator
degree s is at most delta. The assumed inequality gives

```text
2^(K-1)/6^s
 >= 2^(M-v-1)/6^(r+E-v)
 = 3^v 2^(M-1)/6^(r+E)
 >=1.
```

The root certificate now proves relative escape under condition (a).

For condition (b), put eta=27/1000 and theta=251/1000.
If R=1/7 and q<251/2000, the root product estimate gives

```text
|Q_0(q)|/N(Q_0)>=eta^s,
(2q)^K/(1-2q)<theta^K/(1-theta).
```

Indeed
(1/7-251/2000)/(1/7+1/2)=27/1000.
Since s<=r+E-v and K=M-v, the ratio of these two bounds
is at least

```text
(1-theta)eta^(r+E)theta^(-M)(theta/eta)^v > 1.
```

The last inequality uses condition (b) and theta/eta=251/27>1.
This proves the second conditional certificate with exactly
the same contact and coefficient prices.

For L=floor(5M/8) and E=O(M/d), the numerical condition
in (a) holds eventually as d tends to infinity. Indeed r=3M/8+O(1)
and 6^3=216<256=2^8, so
1-(3/8)log_2 6 is strictly positive. For (b), the exact
inequality

```text
27^3 1000^5 > 251^8
```

is eta^3>theta^8. Thus
(3/8)log eta-log theta>0. The logarithm of
(1-theta)eta^(r+E)/theta^M has this positive coefficient
of M, with an O(M/d)+O(1) remainder, and tends to infinity.

## Cofinal choice of the evaluation band

Write alpha=log_2 3. It is irrational: a rational equality
alpha=u/v with positive integers would give 3^v=2^u.
For d=n+6,

```text
q_n=2^(-2-{d alpha}).
```

Consequently 1/8<q_n<251/2000 exactly when

```text
log_2(500/251)<{d alpha}<1.
```

This is a nonempty open interval. For completeness, an
irrational rotation visits every nonempty open interval
cofinally. Given an interval of width w, pigeonholing Q+1
fractional parts into Q equal intervals, with 1/Q<w,
gives an integer h>0 with 0<||h alpha||<w.
Put delta=||h alpha||. The points jh alpha modulo 1 for
0<=j<=floor(1/delta) have every circular gap at most delta:
they are the successive steps of size delta in one of the
two directions before completing one circuit. Their translate
by any N alpha therefore meets the interval. Some integer
N+jh>=N visits it, and N was arbitrary.

Applying this to the displayed interval proves the cofinal
choice of n. It imposes no condition on the binary word.
To use this selection, the structural hypotheses must be
proved cofinally within this band, for example at all its
sufficiently late indices. Cofinality of another set of
indices alone would not justify its intersection with the band.

These calculations price the common-function branch under
either pair of explicit structural hypotheses. They prove
neither common-function structure nor the root bound for
the full arbitrary-choice family.

This is an author-recorded proof by Plasma AI. No published
recurrence classification or finite search is a premise.
