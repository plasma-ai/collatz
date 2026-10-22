[cut]

Notation: L3 = log2(3) = ln 3 / ln 2, and
x^(14.3) is the positive real t with t^10 = x^143, so 14.3-power
comparisons reduce to 10th-power exact-rational comparisons.

[cut]

## 1. The result

**Theorem.** For all integers p and all integers q >= 1:

    |L3 - p/q| > 1 / (360 * q^(143/10)).

That is EIM(mu, kappa, q0) = (14.3, 360, 1): two-sided (it covers an
upper-side-only consumer a fortiori), strict, effective (every
constant explicit), valid from q0 = 1 with no exceptional q.

## 2. Source theorem (published; consumed as published)

**Proposition (G. Rhin, 1987).** Let u0, u1, u2 be rational integers
with H = max(|u1|, |u2|) >= 2. Then

    |u0 + u1 ln 2 + u2 ln 3| >= H^(-13.3).

An asymptotic companion (for H >= H0, H0 effectively computable but
not printed anywhere located, the exponent improves to 7.616) is NOT
used here. Logarithms are natural: for (8) Rhin's Appendix (p. 162)
integrates rational functions H_n(x)/x^(n+1) over [2, 3] and [3, 4],
producing linear forms in 1, ln(3/2), ln(4/3); the chapter prints no
proof of (7), saying (p. 160) only that it rests on the best
simultaneous approximations of ln 2 and ln 3 for q <= 7.32 * 10^12;
and every restating source uses the natural-log convention.

Primary reference: G. Rhin, "Approximants de Padé et mesures
effectives d'irrationalité", Séminaire de Théorie des Nombres, Paris
1985-86 (ed. C. Goldstein), Progress in Mathematics 71, Birkhäuser,
1987, pp. 155-164; the Proposition is on p. 160. MR 90k:11089, DOI
10.1007/978-1-4757-4267-1_11.

[cut]

## 3. Normalization and the certified window

### 3.1 Normalization (ln to log2), exact

For integers p and q >= 1, multiplying and dividing by q ln 2 > 0:

    |L3 - p/q| = |q ln 3 - p ln 2| / (q ln 2).

### 3.2 The certified window

Four integer power comparisons (evidence: window checks):

    2^79 < 3^50        iff  79/50 < L3
    3^5  < 2^8         iff  L3 < 8/5
    3^2050 > 2^3249    iff  L3 > 3249/2050 = 79/50 + 1/205
    3^205  < 2^327     iff  L3 < 327/205  = 8/5  - 1/205

together with the exact identities 3249/2050 - 79/50 = 1/205 and
8/5 - 327/205 = 1/205. Hence the strict floors

    L3 - 79/50 > 1/205    and    8/5 - L3 > 1/205.

## 4. The case split

### 4.1 Case A: p/q outside the open window (79/50, 8/5)

This covers all p <= 0, every q for which no integer lies in the open
interval (79q/50, 8q/5) -- in particular q = 1, since no integer lies
in (1.58, 1.6) -- and the boundary rationals themselves. If
p/q <= 79/50 then L3 - p/q >= L3 - 79/50 > 1/205; if p/q >= 8/5 then
p/q - L3 >= 8/5 - L3 > 1/205. For q >= 1,
360 * q^(14.3) >= 360 > 205, so

    |L3 - p/q| > 1/205 > 1/(360 * q^(14.3)).    (strict)

Rhin's Proposition is not used in Case A.

### 4.2 Case B: 79/50 < p/q < 8/5 -- hypothesis check

Inside the window p/q > 79/50 > 1 with q >= 1 forces p > q >= 1,
hence p >= 2 and

    H = max(|u1|, |u2|) = max(p, q) = p >= 2

for the integer triple (u0, u1, u2) = (0, -p, q). Taking u0 = 0 is
legitimate: the height ranges over u1, u2 only and u0 is a free
integer -- the convention every source states or uses (Simons-de
Weger's application, read in the authors' 2010 revision, takes exactly
u0 = 0; and even under a u0-inclusive height convention the
application is unaffected, since max(0, p, q) = p). So Rhin's
hypothesis holds at EVERY in-window pair, and the Proposition gives

    |q ln 3 - p ln 2| >= H^(-13.3) = p^(-13.3).

### 4.3 Case B: conversion chain

By 3.1, 4.2, and then the strict in-window bound p < (8/5) q
(monotonicity of x -> x^133 on positive reals gives
p^(-13.3) > ((8/5) q)^(-13.3)):

    |L3 - p/q| = |q ln 3 - p ln 2| / (q ln 2)
               >= p^(-13.3) / (q ln 2)
               >  1 / ((8/5)^(13.3) * ln 2 * q^(14.3)).    (strict)

The kappa bracket closes the chain: with ln2_hi a certified rational
upper bracket of ln 2,

    (8/5)^133 * ln2_hi^10 < 360^10    (exact rational comparison)

implies (8/5)^(13.3) * ln 2 < 360, hence

    |L3 - p/q| > 1 / (360 * q^(14.3)).    (strict)

The evidence certifies the bracket two-sidedly -- also
(8/5)^133 * ln2_lo^10 > 359^10, i.e.
(8/5)^(13.3) * ln 2 in (359, 360) with true value near 359.44 --
so kappa = 360 is valid and carries no hidden slack.

### 4.4 Combination, strictness, sidedness

Cases A and B cover every integer pair (p, q) with q >= 1. The final
inequality is STRICT although Rhin's is non-strict, because every
case chain contains at least one strict step (Case A: both steps;
Case B: the p < (8/5) q step and the kappa bracket). The derivation
never distinguishes p/q < L3 from p/q > L3, so the measure is
TWO-SIDED. Why mu = 14.3: the q ln 2 division of 3.1 costs one power
of q on top of Rhin's 13.3 (via p < (8/5) q), so mu = 1 + 13.3; kappa
= 360 absorbs (8/5)^(13.3) * ln 2.

[cut]
