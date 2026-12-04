---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/rationality
title: "Thin-digit rationality and Hankel limits"
desc: "The rationality criterion is native-exclusion-equivalent; finite integral words retain arbitrarily large odd minors, and centering leaves a finite order ceiling."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Thin-digit rationality and Hankel limits

***

With F(X)=sum e_s X^s define

    G(X) = (8Y+X F(X))/(8-9X) = sum y_s X^s.

G has all coefficients in Z exactly when Y is an ordinary integer native
source through every prefix. Accordingly the statement

    F has binary coefficients, Y is an integer,
    G has integer coefficients  ==>  F is rational.

is equivalent to GE_9/8. Here is the complete direction that is sometimes
left implicit. A rational series with coefficients in a finite alphabet is
eventually periodic: its fixed linear recurrence determines the next digit
from a finite tuple of preceding digits. For a periodic tail of length h,
its native source is

    -sum_(i<h) e_i 8^i 9^(h-1-i)/(9^h-8^h),

which lies in [-1,0]. Iterating r periods forces the tail source to be
congruent to this fraction modulo 8^(rh); the denominator is odd, so equality
follows in the 2-adic integers. Each inverse prefix map (8y-e)/9 preserves that interval.
Thus an integral Y is 0 or -1, and compatibility forces its constant digit
word. Conversely GE and reflection leave only those two constant series.

The criterion is unproved; it is not a strictly weaker input. The ordinary
Borel-Dwork radius argument cannot fill it: the supplied meromorphic discs
have limiting radius bound 1 at each place, not a product strictly greater than 1. This is an
application limit, not a claim that analytic continuation is impossible.
The strict inequality is explicitly part of the criterion in Fresan's
Theorem 1.2, [the Bourbaki account](https://www.bourbaki.fr/TEXTES/Exp1197-Fresan.pdf), section 1.1;
Kedlaya's Theorem 11.1.4 gives the two-place version,
[the lecture notes](https://kskedlaya.org/weil-cohom/chapter-11.html). No theorem from these sources
is imported as an exclusion of a native source.

Controls: all 8190 binary periodic words of lengths 1..12 give rational
sources in [-1,0], with integer sources exactly -1,0. Dropping digit thinness
fails at 3/2: y_(s+1)=(3y_s+(y_s mod 2))/2 gives an infinite positive ordinary
integer path from every Y>=1. Its digit series cannot be rational by the same
periodicity argument. The check follows Y=1 for 1024 steps.

## No source-independent finite Hankel rank or divisibility

Every binary word e_0,...,e_(L-1) has one native residue modulo 8^L:

    Z_e = -sum_(i<L) e_i 8^i 9^(-i-1) mod 8^L.

Its least positive representative supplies all L actual integral transitions.
For every r>=2 take L=2r-1 and the word whose sole 1 is at position r-1.
The r-by-r matrix (e_(i+j)) is the anti-identity, so its determinant is
(-1)^(r(r-1)/2). This gives an arbitrarily large nonzero, odd Hankel minor
on a positive finite native path. It refutes any fixed rank cutoff independent
of the original, or automatic positive 2-adic divisibility of these minors.
It does not refute eventual finite rank with an original-dependent cutoff.
The evidence retains exact positive sources for r=2,3,4,6,12,24,48.

A stronger finite size test uses the length-263 binary period that is 1 at
nonzero quadratic residues modulo 263 and 0 elsewhere. For its 263-by-263
Hankel matrix E, all circular correlations were checked exactly:

    E E^T = 66 I + 65 J,
    |det E| = 131*66^131 > 8^262.

The determinant follows from the eigenvalues of the displayed Gram matrix:
one eigenvalue is 131^2 and the other 262 are 66. A single positive source
realizes the required 525 digits. Its complete word and integer are in the
evidence assets. This proves that binary cardinality by itself does not give the proposed
small-determinant estimate. Smaller orders 7 and 31 were also checked by
fraction-free determinant elimination. Nothing here constructs an infinite
positive source at 9/8.

## Centered Hankel bound and its order limit

Repair the estimate using z_s=y_s+1/2. Then

    z_(s+1)-(9/8)z_s = (e_s-1/2)/8,

whose absolute value is 1/16. Let H_r^(s)(z) be the r-by-r Hankel determinant.
Although every entry is half-integral, 2H_r^(s)(z) is integral: adding the
constant matrix J/2 to the integer Hankel matrix has rank one, so the
multilinear determinant expansion uses at most one column from J/2.
Descending row elimination and Hadamard give

    2|H_r^(s)(z)|
      <= 2 r^(r/2) (Y+1) (9/8)^(s+r-1) / 16^(r-1).       (H)

This uses y_j < (Y+1)(9/8)^j, valid along every positive legal finite prefix.
If the right side is below 1, this particular minor vanishes. The exact
squared inequality and integrality were checked for 20480 same-source minors
(all words of length 12, orders 2..6); 16816 minors were nonzero.

The strongest source threshold supplied by (H) at shift s=0 occurs at r=74:
its largest integral Y is 505849085875933. This is only the threshold for
forcing **one minor to vanish**, not an exclusion of all sources up to it.
The cutoff was found by exact comparisons of the squared rational thresholds
for 2<=r<=202. For r>=203, (9/8)*sqrt(r)/16>=1, so the right side of (H)
is already above 1 for every positive Y. Positive shifts only worsen it.
Thus (H) cannot force eventual vanishing at arbitrarily large orders, nor
uniformly in all shifts; it supplies no rationality proof.

Centering gains a factor 2 per eliminated row while
paying only one factor 2 in integrality. The remaining loss is r^(r/2), not an
omitted denominator. Native-input suppression of those determinants, or a
proved analytic continuation beyond the available discs, remains missing.
Naming either desired property is not a construction of it.
[[theory/models_computation/annular_gluing/L12841_centered_native_hankel/_index|L12841 records the centered determinant bound]] with its full hypotheses and proof.
