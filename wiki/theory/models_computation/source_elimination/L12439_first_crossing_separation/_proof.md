---
name: theory/models_computation/source_elimination/L12439_first_crossing_separation/_proof
title: "First inverse price crossings cannot expand through the certified clock range: argument"
desc: "An exact rational logarithm certificate excludes a leading multiplier above one at every first price crossing with both clocks at most 2^4096."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:21:45Z
---

# First inverse price crossings cannot expand through the certified clock range: argument

[[theory/models_computation/source_elimination/L12439_first_crossing_separation/_index|Claim and standing]]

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


## A first-crossing inequality

The shifted forward maps are O(H)=3H/2 and E(H)=(H+1)/2. Thus an
actual source prefix has

\[
H_s=\frac{3^a}{2^s}R+\gamma_s,\qquad\gamma_s\ge0,
\]

because gamma starts at zero and is sent to 3gamma/2 or
(gamma+1)/2. Let h_i be the actual inverse states, u_i=2^i/3^(b_i),
and e the number of E letters. The exact subtraction identity is

\[
h_i=u_i(H_s-S_i),\qquad
S_i=\sum_{\substack{j\le i\\j\text{ is E}}}u_j^{-1}.
\]

Before each E, the first-crossing assumption and S>=0 imply
u_(j-1)>=R/H_s; hence u_j=2u_(j-1)>=2R/H_s. Therefore
S_l<=e H_s/(2R). Since e<=l<=L=2^4096<R, a strict final crossing
h_l<R implies

\[
\lambda<\frac{2R}{2R-e}.
\]

If lambda>1, this is a very short interval above one. Its logarithm
satisfies, using ln(2)>1/2 and -ln(1-z)<=z/(1-z),

\[
0<\log_2\lambda<\frac{2l}{R}<\frac{4L}{2^N}.
\tag{1}
\]

## The finite separating rational

The exact integers p0,q0 in `evidence/assets/log_separation.json` obey

\[
\gcd(p_0,q_0)=1,\qquad q_0>2L,\qquad
\left|\log_2 3-\frac{p_0}{q_0}\right|<\frac1{2Lq_0}.
\tag{2}
\]

They are checked against fresh rational intervals, not a library
floating-point logarithm. For d=3 and d=2 respectively use

\[
\ln\frac{d+1}{d-1}
 =2\sum_{k\ge0}\frac1{(2k+1)d^{2k+1}}.
\]

This identity follows by integrating the geometric series on [0,1/d].
At 8256 binary fractional bits, round down the first M=4130 terms.
The total rounding error is less than M grid units; the omitted tail
has scaled bound

\[
\frac{2\,2^{8256}d^2}{(2M+1)d^{2M+1}(d^2-1)}<1.
\]

Adding M+1 grid units gives a strict upper interval endpoint. Dividing
the positive ln3 interval by the ln2 interval proves (2) and also
ln2>1/2. The checker verifies q0 has 4100 bits and 8Lq0<2^8199.
No outside approximation theorem is used; the retained rational is
only a proposed witness whose inequalities are checked directly.

For integers p,q with 0<|q|<=L, reduction of p0/q0 and q0>L
give |p q0-q p0|>=1. Consequently

\[
|p-q\log_2 3|>\frac1{2q_0}.
\tag{3}
\]

For q=0 a positive value is an integer and obeys the same bound.
But log2(lambda)=(l-s)-(b-a)log2(3), and |b-a|<=L. Since
N>=181549864782>8199, (3) contradicts (1). Thus lambda<=1.
If H_s<R before any inverse letter, its nonnegative offset already
gives 3^a/2^s<1.

Unique prime factorization shows that lambda=1 requires l=s and b=a.
At the low cut that means l=34,b=23. The complete fixed-digit
certificate in
[[theory/models_computation/source_elimination/L12438_conditioned_packet_measure/_index|L12438 excludes every such word except the return to R]],
so there lambda=1 cannot pay. No analogous uniqueness assertion is
made at every later cut.

The estimate uses the ordinary lower bound R>2^(N-1), actual native
paths, and the first crossing. Ternary admission alone supplies none of
those hypotheses. The 3x-1 shifted affine offset has the opposite sign
for E, and 5x+1 has a different homogeneous multiplier; the theorem
does not assert termination for either control.
