---
name: theory/models_computation/source_elimination/L12436_nonpower_packet_payer/_proof
title: "A nonpower packet payer with its full canonical clock: argument"
desc: "A ternary parameter class admits a literal 1 versus 39+v merger whose physical defect cancels two nonzero parts."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:21:45Z
---

# A nonpower packet payer with its full canonical clock: argument

[[theory/models_computation/source_elimination/L12436_nonpower_packet_payer/_index|Claim and standing]]

Throughout, T(x)=x/2 for even x and (3x+1)/2 for odd x. A canonical rank
is a positive even integer coprime to 3; its head is one less. Put

\[
D=3^{23}=94143178827,\quad C_0=452462283127,\quad
N=181549864782+188286357654j,\quad
R=\frac{2^{N+36}-C_0}{D}+1.
\]

For every ordinary j>=0, R is canonical and
2^(N-1)<R<2^N. The literal word W0=(OOE)^10 EOOO has length 34,
23 odd letters, and physical constant C0-5*2^34. It sends R-1 to
2^(N+2)-5; its shifted endpoint is H0=2^(N+2)-4.
The full-divisor and parity argument is also supplied in
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's packet construction]],
which is the dependency used here, not its guarded post-exit payer.

For completeness, P=188286357654=2D satisfies 2^P=1 modulo 3D,
and 2^(N0+36)=C0 modulo 3D. Hence the original head is odd and
divisible by 3. Its binary residue modulo 2^34 is
-C0/D, which yields W0. The inequalities 2^36<D<2^37 and
(2^37-D)2^39>C0-D prove the displayed price bounds since N>=N0>40.
All these small comparisons are recomputed in the evidence.


## Literal identity and admission

Let K=153306934545490679157952 and let V be the word in the statement.
For a forward word of length t with b odd letters, write
T_V(n)=(3^b n+delta)/2^t. Direct recurrence on V gives
(t,b,delta)=(39,25,2044221078883). Substitution of R and Q0 gives

\[
2^{39}\bigl(3(R-1)+1\bigr)
 =2\bigl(3^{25}(Q_0-1)+\delta\bigr).
\]

This is the full physical two-clock equation. In the corresponding defect,
the homogeneous term is 3538686343878 and the constant term is its negative;
neither is zero. No separate coefficient matching is imposed.

The elementary binomial lifting identity gives

\[
v_3(2^{P k}-1)=24+v_3(k)\qquad(k\ne0).
\]

Indeed v3(2^P-1)=24, checked modulo 3^25. If a unit is 1 modulo 3,
cubing increases its distance valuation by exactly one; raising it to an
exponent coprime to 3 preserves that valuation. These two facts prove the
identity, also for negative k by inversion. Consequently 3^47 divides
2^(N+74)-K on exactly one parameter class modulo 3^23. Modular
exponentiation verifies that class is j=63656811858. K has exactly six
factors of 2 and N+74>6, so v2(Q0)=6.

The word V is native once its endpoints are ordinary integers. If a
forward letter uses the wrong binary parity, its value acquires negative
2-adic valuation; every subsequent E or O makes that valuation still more
negative. It cannot end at the integral T(R-1). Thus all letters are
literal. Equivalently, reversing V gives inverse E(H)=2H-1 and
O(H)=2H/3 in H=x+1, and a negative 3-adic valuation cannot be repaired.
Positivity follows from the formula and N>=N0, or from this actual
positive inverse trajectory.

## Original price and canonical normalization

Direct subtraction, with the entire denominator retained, gives

\[
3^{47}(R-Q_0)
 =7551629537\,2^{N+36}+52107036005754585189652>0.
\]

For the ordinary integer Q0 its finite valuation v=v3(Q0) exists.
The rank Q=(2/3)^v Q0 is positive, even and 3-free, and Q<=Q0<R.
Starting from Q-1, v consecutive O letters reach Q0-1: at every
intermediate step the shifted rank has at least one remaining factor of 2.
The actual donor clock is therefore 39+v.

Write

\[
j_*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
\qquad j_1=j_*+2^{1160}.
\]

Then j1 is in the paying class. The valuations at j1+t*3^23 for
t=0,...,5 are 0,1,0,0,3,0, so omitting normalization would give false
clocks on the same class. At j1 the canonical donor has v2(Q)=6 and
Q>64, so it is not a power of two. No classification of the donor odd
part on the whole parameter class is needed. The ordinary fixture j*+2^256 is outside this
class; this says nothing about its other possible donors.
