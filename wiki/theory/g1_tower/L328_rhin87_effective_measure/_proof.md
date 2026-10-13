---
name: theory/g1_tower/L328_rhin87_effective_measure/_proof
title: 'Proof of L328: EIM(14.3, 360, 1) for log2(3) from Rhin''s 1987 Proposition'
desc: |
  Proof of L328: Rhin's 1987 Proposition (consumed as published,
  provenance chain stated), the exact ln-to-log2 normalization, the
  certified window 79/50 < log2(3) < 8/5 with strict 1/205 floors,
  the Case A / Case B split with the H = p >= 2 hypothesis check,
  the two-sided kappa bracket, strictness and sidedness accounting,
  the CF-denominator control form, and the G1 u=1 consumption
  threshold certified in (294.03, 294.05).
tags: []
sources: []
created: 2026-07-23T20:28:19Z
updated: 2026-10-07T20:21:14Z
---

# Proof of L328: EIM(14.3, 360, 1) for log2(3) from Rhin's 1987 Proposition

***

Every step below Rhin's Proposition is exact -- an integer power
comparison, an exact rational identity, or a cited published theorem
-- and every machine-checkable step is certified by
`evidence/main.py`. Notation: L3 = log2(3) = ln 3 / ln 2, and
x^(14.3) is the positive real t with t^10 = x^143, so 14.3-power
comparisons reduce to 10th-power exact-rational comparisons.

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
10.1007/978-1-4757-4267-1_11. The primary text is carded on the
linear-forms shelf and read directly (p. 160 confirms the
Proposition at H >= 2 with no threshold), and three independent
agreeing published restatements plus two digit-level cross-checks
corroborate it --
the full provenance chain, with the exact quotes, lives in
[sources_and_sharpening.md](sources_and_sharpening.md), and the
decisive artifact (Wu 2000, thesis directed by Rhin, p. 82
Proposition III-1.1, the complete formal statement) was read as a page image,
`evidence/assets/wu2000_p82_prop_III_1_1.png`, which is not held, since no
license on record permits its redistribution. The transcendence-theoretic input
itself is consumed as published, not re-derived.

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

## 5. The CF-denominator control form

The measure is equivalent to a growth control on the
continued-fraction denominators of L3: **q_{k+1} < 360 * q_k^{13.3}
for all k >= 0.** From the Dirichlet bracket for consecutive
convergents, |L3 - p_k/q_k| < 1/(q_k q_{k+1}), and the measure,
|L3 - p_k/q_k| > 1/(360 q_k^{14.3}):

    1/(360 q_k^{14.3}) < 1/(q_k q_{k+1})
    ==>  q_{k+1} < 360 * q_k^{13.3}.

(Conversely a denominator control of this shape recovers a measure
of the same exponent up to the standard convergent sandwich -- the
two forms are the same interface read on the two sides of the CF.)
The evidence certifies the control exactly, as
q_{k+1}^10 < 360^10 * q_k^133 on every certified consecutive
convergent pair.

## 6. The consumption line (G1 u=1 / door G2'-Z)

The u=1 depth-reduction formula prices the kill under an
EIM(mu, kappa, q0) as: kill fires at

    log2 X_f > (mu - 1) * log2 O + log2 kappa + log2(N + 2) + 53/100.

With (mu, kappa) = (14.3, 360), i.e. mu - 1 = 133/10 exactly:

    log2 X_f > (133/10) * log2 O + log2 360 + log2(N + 2) + 53/100.

**At N = O = 10^6 the right side T is certified to lie in
(294.03, 294.05)** -- by two unrelated routes in the evidence: a
rational bracket built from certified ln enclosures, and a
single-shot integer route,
100 T = log2(10^7980 * 360^100 * 1000002^100 * 2^53), pinned by
2^29403 < P < 2^29405 and bit-length floor(100 T) = 29404 (so T is in
fact in (294.04, 294.05)). **Kill line: any X_f with
log2 X_f >= 294.05 satisfies the strict inequality -- in particular
X_f >= 2^295 comfortably kills.** The additive constant 53/100 is the
reduction's own, consumed as printed; the evidence certifies its safe
rounding direction, 2^53 * ln2_lo^100 > 1, i.e.
53/100 > log2(1/ln 2) = 0.5288... The formula's provenance (including
the cycle inequality behind it) rides with the G1 u=1 reduction, not
with this claim: this section certifies the arithmetic OF the
consumption only.
