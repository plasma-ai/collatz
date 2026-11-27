---
name: theory/models_computation/sparse_transport/L5160_finite_odd_inverse_constructor/_proof
title: "Proof: complete inverse construction at a finite odd budget"
desc: "A first-crossing bound controls every even tail; coupled progressions retain exact ternary guards and size inequalities."
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# Proof: complete inverse construction at a finite odd budget

***

Write I_E(n)=2n and I_O(n)=(2n-1)/3, the latter used only when
integral. Truncate any successful inverse path at its first value below
H. Every earlier value is at least H. Each I_O multiplies its input by
at least gamma_H=(2H-1)/(3H), whereas I_E multiplies it by two.
Thus the first smaller value satisfies

\[
H>p\ge M2^d\gamma_H^q\ge M2^d\gamma_H^K.
\tag{1}
\]

If the rational upper bound in (1) is A/B, then
2^d<=floor((A-1)/B). This gives a finite d bound or excludes a crossing.
All words with q<=K and this d bound can be enumerated and checked for
literal integrality and positivity. A longer word that has already
crossed below H need not obey this bound; existence is decided by its
first crossing.

Consecutive inverse O letters can be compressed exactly:

\[
I_O^r(n)=2^r(n+1)/3^r-1,\qquad r\le v_3(n+1).
\tag{2}
\]

Every admissible run length, including zero, followed by one E parses
all words. Endings inside runs must also be checked. Applying all
remaining allowed O letters formally gives a lower bound on every
continuation while that lower bound is at least H, so it is a valid
prune. No arbitrary bound on an intermediate integer is needed.

For a known forward word from H with a letters and b odd letters,
write M=(3^b/2^a)(H+1)-c_0. Starting from c=1, forward O and E
send c to (3c-1)/2 and c/2. Both preserve c<=1. Under inverse
letters c<=(2^d), including negative or fractional c. For K=b+E put
beta=2^(b-a)(2/3)^E. A second valid bound, when its denominator
is positive, is

\[
p\ge2^d[\beta(H+1)-1],\qquad
2^d<\frac{H}{\beta(H+1)-1}.
\tag{3}
\]

Equation (1) remains available when that denominator fails.

## Whole arithmetic progressions

A length-a parity word is unchanged when its starting integer is changed
by a multiple of 2^a. This follows inductively: after r letters the
difference is 3^(odd count) times that multiple divided by 2^r.
Thus all a letters are fixed on the progression in the statement, and
its endpoint is exactly M(z). Its final parity is not part of the word.

For each z with M(z)>=H(z), apply (1). The ratio H(z)/M(z) lies
between H0/M0 and its limiting ratio 2^a/3^b. Also
H(z)>=H0 and gamma_H(z)>=gamma_H0. This proves the uniform bound

\[
2^d<R_{\max}/\gamma_{H_0}^{b+E}.
\tag{4}
\]

If M(z)<H(z), the zero-letter word is already a witness. It is an
explicit linear inequality in z. Bound (3) can also be made uniform
using H0 when its denominator is positive: beta<=1, and
(t-1)/(beta*t-1) is nonincreasing on that domain.

Initially the endpoint is M0+3^(b+D)z. Until the odd count reaches
b+D, an inverse O is integral either for the whole current class or
for none of it. Its coefficient of the parameter is divisible by three.
After that reserve, write a class and its current value as

\[
z=s+3^e u,\quad 0\le s<3^e,\quad u\ge0,\qquad
n=n_0+n_1u,\quad e=q-b-D.
\]

Here n_1 is a positive ternary unit. Inverse E doubles n_0,n_1.
Inverse O selects the unique digit l modulo three with
2(n_0+n_1 l)-1=0 mod 3. Substituting u=l+3u' gives

\[
s'=s+3^e l,\quad e'=e+1,\quad
n'_0=(2(n_0+n_1l)-1)/3,\quad n'_1=2n_1.
\tag{5}
\]

This preserves the guard exactly. Original units divisible by three
are excluded as part of the domain, not assigned zero mass. In a fixed
guard the conditions 0<n<H(z) are linear integer inequalities in u.
Thus each bounded word gives an exactly computable interval, possibly
empty, finite or infinite. The finite union over the word set bounded
by (4) is the claimed description. Negative conclusions require every
remaining interval to have been processed.

The retained parser compresses odd runs and can stop at a successful
tail interval, reporting its lower threshold. That optimization alone
does not decide the finitely many smaller parameters below that
threshold. They remain explicitly unresolved unless separately searched.
In the reported coupled corner calculations all thresholds are zero
and there are no finite-only certificates, so this limitation does not
affect those negative complements.

This is an integer construction, not a density argument. The number
q-b of fractional odd steps and the choice of forward clock remain
unbounded variables in the whole-source production problem.
