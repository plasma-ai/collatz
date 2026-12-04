---
name: theory/g0_cycles/L8607_mixed_barycenter_exclusion/_proof
desc: "Ternary divisibility and disjoint six-free slope norms exclude genuine mixed H/L cancellation."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8607_mixed_barycenter_exclusion/_proof

***

## Statement and standing

For each fixed logarithmic endpoint radius, all sufficiently large BOD
sources have no complete positive-degree closing-coefficient cancellation
between a genuine H presentation (one initial, two terminal labels) and a
genuine L presentation (two initial, one terminal label). The two heights
at the same end are distinct. Actual primitive divisors and signed
normalizing units are retained. The L terminal may occur before, inside,
or after the H terminal interval.

This is an author-recorded proof, tier 0. It neither uses nor validates the
mixed virtual-word extension of L8602. In particular, a virtual odd state
need not remain odd under subsequent actual letters: exponent 3 sends -1
to -1/4. No independent review or integer-cycle conclusion is asserted.

## Full coefficient equations

Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the literal BOD, DENS and HW conventions]].
Write initial states as
\(x_i=\mu_i x_0+b_i\), with \(\mu_i=3^i/2^{S_i}\), \(b_0=0\).
For \(i>0\), \(b_i\) is a dyadic rational of ternary valuation zero:
the numerator recurrence is \(B_{i+1}=3B_i+2^{S_i}\).
Write terminal states as \(x_i=Qv_i x_0+a_i\), with \(Q=2^k\).
Backward iteration from \(x_{K-1}=(Qx_0-1)/3\) gives
\(v_3(v_i)=-(K-i)\), and each \(v_i\) is a signed 2,3-unit.

For H labels \(a_H;b_H<c_H\), put
\[
 r=c_H-b_H,\quad F_H=\sum_{b_H\le i<c_H}e_i,\quad
 d_H=h_{c_H}-h_{b_H}\ne0,\quad \rho_H=3^r/2^{F_H}.
\]
The common scale of the terminal weights is proportional to Q. In the
temporal orientation the raw form, divided by its primitive divisor, has
the same ratios of positive-degree coefficients as
\[
 Q B_H(x_{c_H}-x_{b_H})
 +(1-2^{-d_H})x_{a_H}+2^{-d_H}x_{b_H}-x_{c_H},
\]
where \(B_H\) is the realized power-of-two ratio after removing Q from
the initial weight. Thus its ratios to the \(Q^2x_0\) coefficient are
\[
 R_0=\frac{a_{c_H}-a_{b_H}}{v_{c_H}-v_{b_H}},\qquad
 R_1=B_H^{-1}\frac{2^{-d_H}-\rho_H}{\rho_H-1}.
 \tag{1}
\]
The harmless reciprocal in the definition of \(B_H\) has no effect on
either prime valuation or N. The ratios here are respectively the
coefficient of Q and the coefficient of \(Qx_0\). The common nonzero
primitive divisor and actual signed normalizer cancel only in these
necessary ratios; their leading-amplitude equality remains required.

For L labels \(a<b;t\), put \(n=b-a\), \(F=\sum_{a\le i<b}e_i\),
and \(d=h_b-h_a\ne0\). Its lower barycenter is \(Mx_0+B\), where
\[
 M=\mu_a\frac{2^d3^n/2^F-1}{2^d-1},\qquad
 B=\frac{2^d b_b-b_a}{2^d-1}.
 \tag{2}
\]
The lower-form identity in the conventions is
\(gT=A(x_t-Mx_0-B)+(x_b-x_a)\), with \(A=Q A_0\).
Its corresponding ratios are \((a_t-B)/v_t\) and \(-M/v_t\).
Consequently cancellation between the two actual forms requires
\[
 B=y_t(q_*),\quad q_*=-R_0,\quad y_i(q)=v_iq+a_i,
 \qquad -M/v_t=R_1. \tag{3}
\]
We prove these necessary equations inconsistent; no sufficiency assertion
or replacement of the actual amplitudes is needed.

## Ternary valuation forces a large positive height gap

The numerator and denominator in the unit-free part of \(R_1\) in (1)
are ternary units. Equation (2) likewise has ternary-unit parenthetic
numerator. The second equation of (3) therefore gives
\[
 v_3(2^{|d|}-1)=a+K-t\ge1. \tag{4}
\]
If this value were one, then \(a=0,t=K-1\).
At \(q_*\) the H endpoints agree. Their value is the rational fixed point
of the intervening word, whose denominator divides \(2^{F_H}-3^r\)
and is prime to three. Every forward formal image is 3-integral, since
the map only divides by powers of two. Thus \(y_{K-1}(q_*)\) is
3-integral, regardless of its binary valuation. But (2) with \(a=0\)
gives \(v_3(B)=-1\), contradicting the first equation of (3).

Hence the valuation in (4) is at least two. The order of 2 modulo 9 is
six, so \(6\mid d\). DENS and HW give \(d\ge-4\), hence \(d\ge6\).
Since \(n\alpha-F>d-1.01\ge4.99\) and \(F\ge n\), we have \(n,F\ge9\).
If \(F\le d\), HW would imply \(n(2-\alpha)<1.01\), hence \(n\le2\),
a contradiction. Thus \(F>d\).

## The two slope norms are disjoint

For the L slope, removal of its powers of two and three is now exact:
\[
 N(M)=3^{v_3(2^d-1)}
       \frac{3^n-2^{F-d}}{2^d-1}.
\]
HW implies
\[
 2^d<3^n2^{1.01-F},\qquad
 \frac{2^{F-d}}{3^n}<2^{-10.99}<1/1024.
\]
Therefore
\[
 N(M)>9(1023/1024)2^{F-1.01}>
 9(1023/1024)128=9207/8>640. \tag{5}
\]

For H with \(d_H<F_H\), stripping units in (1) gives
\[
 N(R_1)=\frac{|2^{F_H-d_H}-3^r|}{|2^{F_H}-3^r|}
 \le\frac{16}{1-2^{-\Delta}},
 \qquad \Delta=|r\alpha-F_H|.
 \tag{6}
\]
Here \(d_H\ge-4\). To justify the numerator bound, divide by
\(\max(2^{F_H},3^r)\); each of the two positive numerator summands
is at most 16 times this maximum.

For every DENS/parity pair \(r,F_H\), \(\Delta>1/26\). For \(r\le35\)
this is a finite rational calculation using
\[
 2^{158496}<3^{100000}<2^{158497},
 \quad 158496/100000<\alpha<158497/100000.
\]
The smallest lower bound in that finite range is \(122/3125>1/26\).
For \(r\ge36\), DENS gives
\(\Delta\ge(\alpha-3/2)r-3>1/26\), using the same lower enclosure.
The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|proof-bearing finite certificate]]
checks all the finite pairs with exact integer and rational arithmetic.

Since \(\log 2>2/3\), \(2^\Delta>1+1/39\), so (6) is strictly less
than 640. If \(d_H\ge F_H\), HW and \(F_H\ge r\) instead force an
all-one word of length one or two and \(d_H=F_H\). Direct substitution
gives norm 1 or 1/5. Thus \(N(R_1)<640\) in all cases.
Because \(v_t\) is a unit, the second equation of (3) contradicts (5).

## Scope and verification

The argument uses positive BOD geometry through DENS/HW and the 3x+1
intercepts through the ternary argument. It does not assume that the
source is one positive integer, and cannot exclude an integer cycle.
Reduced pairs and fallbacks are outside the genuine mixed hypotheses;
their separate interfaces remain in
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/reduced_presentations|the full presentation accounting]].
The exact finite separation certificate and native control identities run
from the shared evidence entry point. The asymptotic conclusion follows
from this proof, not from a finite matching census.
