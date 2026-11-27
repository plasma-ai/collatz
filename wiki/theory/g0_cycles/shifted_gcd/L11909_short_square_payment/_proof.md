---
name: theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_proof
title: "Proof of the proper-square payment"
desc: "A shorter periodic reference supplies a nonzero ordinary multiple of the complete two-copy context modulus."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# Proof of the proper-square payment

***

Put

\[
a=3^{266},\quad b=2^{422},\quad
\alpha=a/b,\quad\beta=3a/(2b),\quad K_0=K/5,
\]

where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

For \(C\in\{K,K_0\}\), write
\(T_x^C(z)=3^{266+x}z/2^{422+x}+C\), with letters
\(x=0\) (A) and \(x=1\) (B). Put \(s(x)=422+x\),
\(r(x)=266+x\). For a nonempty binary word, start at
\(P=Q=1,S=0\) and append letters by

\[
P\leftarrow3^{r(x)}P,\qquad
S\leftarrow3^{r(x)}S+2^{s(x)}Q,\qquad
Q\leftarrow2^{s(x)}Q,
\]

where the right sides use the old values. Then
\(T_w^C(z)=(Pz+CS)/Q\). Put \(D=Q-P\). A positive-closing
word means \(D>0\); its unique positive rational closed phase is
\(z=CS/D\). A primitive word has no smaller cyclic period.


## Full contexts and ordinary points

A context has \(p\ge0\) past letters and \(f\ge1\) future letters,
including the input letter at the current phase. Its modulus is

\[
M(c)=2^{1+\sum_{h=0}^{f-1}s(w_h)}
     3^{266+\sum_{h=-p}^{-1}r(w_h)}.
\]

The dyadic residue is obtained from the exact valuation at the last
future input, then inverting the previous future rows. The triadic residue
starts at \(C\pmod a\) before the prescribed past, then passes those
past rows forward. The least simultaneous residue is \(\rho_C(c)\).
This defines one residue modulo the full product, not separate choices
of future and past inputs. A symmetric radius \(j\) means \(p=j,f=j+1\).

Every rational closed phase has denominator prime to six. Its numerator
has the exact dyadic valuation of its input letter: in the formula for
\(S\), its first summand has strictly smaller dyadic valuation than all
later summands. Also \(CS/D\equiv C\pmod a\), since
\(S\equiv Q\pmod a\) and \(D\equiv Q\pmod a\).
Rotation and iteration give both full-context residues at every phase.
The maps preserve the common reduced denominator, since it is prime to six.
Thus one ordinary phase forces every rotated phase to be ordinary, with
its exact prescribed valuation. This proves

\[
\text{ordinary closure at offset }C\quad\Longleftrightarrow\quad D\mid CS.
\]

Two ordinary phases with the same complete context differ by a multiple
of \(M(c)\). In a primitive closed word the phases are distinct: equal
values would have equal exact valuations and equal deterministic futures,
forcing a smaller cyclic word period. These facts also explain why local
rational compatibility alone cannot substitute for an ordinary source.

## Proper-square payment

Let a primitive ordinary cycle have period m, and suppose VV, with
|V|=t<m, starts at a phase Z. Let P_V,Q_V,S_V be its complete data.
The rational fixed point of V has the same two future copies and the
base congruence C mod a. Consequently

    D_V*Z-C*S_V is divisible by 2*a*Q_V^2.          (S1)

It is a nonzero integer. Equality to zero would make Z the fixed point
of V, whose exact valuations determine its entire future, forcing the
original cycle's least period to divide t. This is how the proof carries
q=1: it uses a genuinely shorter reference, not an assumption that the
target cycle is nonordinary.

Since beta>1, |D_V|<=Q_V*beta^t and S_V<=t*Q_V*beta^t. From (S1),

    Z+C*t >= 2*a*(b/beta)^t
           > 2*a*(5b/6)^t > 2^(422+421*t).         (S2)

No published logarithm theorem is used in (S1)-(S2). The rough constants
are chosen for transparent exact inequalities, not claimed optimality.


Here the argument applies for either C=K or C=K0. The reference divisor
is a unit at two and three, including when it is negative. The ordinary
hypothesis is used precisely when its nonzero numerator is bounded below
by the whole modulus. The congruence itself holds locally for rational
controls and gives no such lower bound there.

**Verification record.** Author-recorded proof, tier 0. The compressed
minimum-phase control in the research analysis is excluded by this payment
at another phase; its exact word counts and bounds are replayed by the
shared evidence. No universal occurrence of a payable square is proved.
