---
name: theory/models_computation/L9709_recurring_affine_rigidity/_proof
title: "L9709 proof"
desc: "A minimum-label bound reduces all grouping lengths to exact signed and positive anchor traces and leaves three affine phase maps."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# L9709 proof

***

## The A anchor

The A fixed point is $-5$. Its image under $H_0$ is the fixed point
of t, which is negative because $3^{2h}>2^{3h}$ and t has positive
affine offset. Its denominator divides a power of six from $H_0$ and
is coprime to six from the closed-word formula. Thus $H_0(-5)$ is a
negative integer. Integer closed endpoints force every intermediate
label integral and odd, by forward powers of two and backward powers
of three; the exponents are exact.

Negate these labels to a positive odd native cycle for $3z-1$.
Its average exponent is $3/2$. If its minimum were at least 7, every
factor $3-1/z$ in its product formula would exceed $\sqrt8$,
contradicting that average. Its minimum is therefore at most 5.
Exact traces from 1,3,5 give only the cycles $(1)$ of type $(1,1)$
and $(5,7)$ of type $(2,3)$. The average singles out the latter.
Hence $H_0(-5)$ is $-5$ or $-7$.

## The B anchor

The B fixed point is $c=23/37$. Its image is positive, because the
target slope $3^{3q}/2^{6q}$ is below one. Its denominator divides
$37$ times a power of six and also the target conductor, so its
reduced denominator divides 37. Scale its cycle by 37 to a positive
odd integer native cycle for $3z+37$. Its average exponent is 2.
If every $z>37$, every product factor $3+37/z$ would be below 4,
a contradiction. Its minimum is therefore at most 37.

Tracing the 19 positive odd starts up to 37 gives exactly

| Cycle, starting at its minimum | Native exponents |
|---|---|
| $(19,47,89)$ | $114$ |
| $(23,53,49)$ | $123$ |
| $(29,31,65)$ | $213$ |
| $(37)$ | $2$ |

All traces close, with longest preperiod 18. The executable evidence
recomputes each trace and every exponent. The minimum bound makes this
an all-period classification of the required anchors, not a finite
period census of arbitrary rational cycles.

For $a\in\{-5,-7\}$ and every phase $z$ in that table, the two
anchor values determine the unique affine candidate:

$$
\lambda=\frac{z-37a}{208},\qquad \beta=a+5\lambda.
$$

Remove candidates with any non-six prime in either reduced coefficient
denominator. The remaining pairs $(\lambda,\beta)$ are
$(1,0),(3/2,1/2),(9/8,5/8)$, as direct finite calculation verifies.
These are precisely the source maps before the first odd step, after
the first step, and after the prefix 12. They rotate each closed native
orbit and preserve every value in its whole-production multiset.

The argument classifies simultaneous functional returns on pure A and
pure B powers. It does not forbid transients, other coefficient rings
or source-dependent maps. The signed anchor is used only to classify
identities, never to exclude an ordinary positive source cycle.
