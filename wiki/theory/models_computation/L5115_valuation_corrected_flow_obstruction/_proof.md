---
name: theory/models_computation/L5115_valuation_corrected_flow_obstruction/_proof
title: "Proof of L5115"
desc: "Two-burst centers defeat every finite polynomial list; a four-burst center fixes the entire specified infinite pair-center record."
tags: []
sources: []
created: 2026-10-26T09:44:12Z
updated: 2026-10-26T09:44:12Z
---

# Proof of L5115

## A family of actual two-burst returns

For h>=3 put

\[
 D_h=3^{h+2}-2^{h+4},\quad B_h=3^h+2^{h+1},\quad
 c_h=-\frac{B_h}{D_h}.                                  \tag{1}
\]

The denominator is positive, odd and prime to 3. Both c_h and
-17/D_h are odd binary integers and ternary units. They solve

\[
 u=\frac{9v+1}{2^{h+1}},\qquad
 v'=\frac{3^h u+1}{8},\qquad
 v'=\frac{3^{h+2}v+B_h}{2^{h+4}},                         \tag{2}
\]

with v=v'=c_h and u=-17/D_h. These negative rational values are
centers used to choose congruences, not orbit states in X.

Choose a sufficiently accurate binary congruence v=c_h modulo 2^R
and any required ternary congruence v=c_h modulo 3^S. The Chinese
remainder theorem gives an infinite arithmetic progression of positive
integer units v. For R sufficiently large, (2) gives positive odd
integer units u and v'. Moreover 9v-1 and 3^h u-1 have binary
valuation exactly one, since their values plus two are divisible by
16 and 8 respectively. Their odd parts plus one are 2^h u and
4v'. Hence these are actual quotient edges

\[
 (2,v)\longrightarrow(h,u)\longrightarrow(2,v').          \tag{3}
\]

No root occurs. Their real expansion factor tends, as v tends to
infinity in the progression, to

\[
 A_h=\frac{3^{h+2}}{2^{h+4}}>1,\qquad
 v'-c_h=A_h(v-c_h).                                     \tag{4}
\]

This also gives arbitrary finite repetitions by increasing the initial
binary precision. It does not give one infinite positive integer path.

## Every finite polynomial correction

The centers c_h are distinct. To see this, write t=(3/2)^h and
c_h=-(t+2)/(9t-16); this strictly increases with t on the range
h>=3. A nonzero polynomial has finitely many roots. Thus for any
specified finite polynomial list one can choose h for which every
P_i(c_h) is nonzero. Choose h still larger if necessary so that
A_h^p>C^2, where C is the proposed edge factor; A_h tends to infinity.

Each P_i(c_h) is integral at both primes 2 and 3 and has finite
valuations. Choose

\[
 R>h+4+\max_i v_2(P_i(c_h)),\qquad
 S>\max_i v_3(P_i(c_h)),                                \tag{5}
\]

increasing R further if needed to realize (3), and taking S>=1.
Polynomial congruence and (4) now imply, for every positive v in the
resulting progression,

\[
 \bigl(v_2(P_i(v)),v_3(P_i(v))\bigr)
 =\bigl(v_2(P_i(c_h)),v_3(P_i(c_h))\bigr)
 =\bigl(v_2(P_i(v')),v_3(P_i(v'))\bigr).                 \tag{6}
\]

The binary precision drops by h+4 in (4); the ternary precision
increases by h+2. This explains why both endpoints satisfy (6).
In particular none of the displayed polynomial values at an integer
endpoint is zero. An empty polynomial list requires only the path
congruences.

Let the positive value of F on this common tuple be eta. The proposed
asymptotic and (4) give

\[
 \frac{w(2,v')}{w(2,v)}\longrightarrow A_h^{-p}<C^{-2}.   \tag{7}
\]

The two actual edge inequalities give the contrary bound
w(2,v')>=C^(-2)w(2,v). This proves part (a). No continuity
assumption on F has been used.

## The full family of pair-center valuations

For the P_h in the statement, the two lowest distinct returns compose
to the actual four-burst itinerary 2,3,2,4,2. Its affine expression and
fixed center are

\[
 v'=\frac{3^{11}v+45811}{2^{15}},\qquad
 c=-\frac{45811}{144379},\qquad 144379=3^{11}-2^{15}.     \tag{8}
\]

At the rational center the consecutive unit coordinates are

\[
 \frac1{144379}(-45811,-16745,-38467,-6307,-45811).        \tag{9}
\]

Every numerator is odd and prime to 3. Sufficient binary and ternary
precision around c therefore realizes (9)'s four branch formulas at
positive integer states, with the required quotient layers. The
integer endpoint is c+(3^11/2^15)(v-c).

Set A(v)=9v+1 and B(v)=1-8v. The exact identity

\[
 P_h(v)=3^h A(v)+2^{h+1}B(v)                             \tag{10}
\]

controls every h simultaneously. At c, direct rational calculation
gives

\[
\begin{array}{c|cc}
 &v_2&v_3\\ \hline
 A(c)&4&0\\
 B(c)&0&4\\
 P_3(c)&11&3\\
 P_4(c)&4&9
\end{array}                                             \tag{11}
\]

For h>=5 the two terms of (10) have distinct binary valuations 4
and h+1, and distinct ternary valuations h and 4. Thus for every
h>=5 the valuation pair of P_h(c) is (4,4).

The same conclusions hold throughout the single simultaneous cell
v=c modulo 2^13 and 3^10: congruences preserve each finite
valuation in (11), and (10) gives the infinite tail. Consequently the
entire tuple V(v), not just a finite truncation, is the fixed tuple

\[
 V_* = ((11,3),(4,9),(4,4),(4,4),\ldots).                 \tag{12}
\]

Choose positive units v=c modulo 2^28 and 3^10. The four-burst
endpoint in (8) is still congruent to c modulo 2^13 and 3^10,
so both endpoints have V(v)=V(v')=V_*. The itinerary is actual and
positive, while v'/v tends to 3^11/2^15>1. With eta=F(V_*)>0,
the ratio argument contradicts forward monotonicity. This proves the
explicit four-burst obstruction for C=1.

## Arbitrary finite edge factors for the infinite family

To handle an arbitrary C, take g=h+1 with h>=3. Write
F_h(v)=A_h v+(1-A_h)c_h for the two-burst map (2). Its composition
F_g F_h has slope A_g A_h, which tends to infinity with h, and fixed
center

\[
 c_{h,g}=\frac{A_g(A_h-1)c_h+(A_g-1)c_g}{A_gA_h-1}.       \tag{14}
\]

The coefficients in this convex combination are positive. Thus c_{h,g}
is strictly between the adjacent centers c_h and c_g. It is not the
zero of any P_k, since the whole sequence c_k is strictly increasing.
It is also strictly below -1/9, so neither 9c_{h,g}+1 nor
1-8c_{h,g} is zero.

For completeness put

\[
 D=3^{h+g+4}-2^{h+g+8},\quad
 N=3^{g+2}B_h+2^{h+4}B_g.
\]

Then c_{h,g}=-N/D. The consecutive unit numerators in the itinerary
2,h,2,g,2, over the common denominator D, are

\[
 -N,\quad -17(3^{g+2}+2^{g+4}),\quad
 -(3^{h+2}B_g+2^{g+4}B_h),\quad
 -17(3^{h+2}+2^{h+4}),\quad -N.                         \tag{15}
\]

Each numerator is odd and prime to 3; D is also prime to 6. Thus a
sufficient simultaneous congruence about c_{h,g} gives an actual
positive integer four-burst path. Its binary precision drops by h+g+8
and its ternary precision increases by h+g+4 over the full return.

At this fixed center put a=v_2(9c_{h,g}+1) and
b=v_3(1-8c_{h,g}). These are finite. The other two valuations of
these coefficients are respectively zero: 9c+1 is a ternary unit,
and 1-8c is odd. For every k>max(a,b), (10) gives the fixed pair
(a,b) for P_k(c). The remaining finitely many P_k(c) are nonzero
and have finite valuations. Consequently a single sufficiently small
simultaneous congruence cell fixes the entire infinite tuple V,
including its infinite tail. Choose the initial cell still smaller to
ensure that both endpoints of (15) lie in that cell.

Along its unbounded progression of positive integer realizations, the
common value of F is a positive constant, and the ratio of the two
weights tends to (A_g A_h)^(-p). Choose h so that
(A_g A_h)^p>C^4. The four edge inequalities require a ratio at least
C^(-4), a contradiction. This proves part (b) for every finite C.

The same witnesses also preclude a bound for the reset operator RG of
the sourced-reset sketch: K retains lowest-layer stays and constant-layer
expansions, G=sum K^t, and R retains the other surviving edges.
Every edge in these four-burst paths changes its layer, so each is
already a reset with a one-state kept block. No boundedness assumption
on the full incoming operator was needed in this argument.

## Scope and the local reserve repair

Writing d_j=3^j-2^(j+1), the centers (1) satisfy

\[
 d_2c_h+1=\frac{72(3^{h-2}-2^{h-2})}{D_h},\qquad
 d_h(-17/D_h)+1=-\frac{72(3^{h-2}-2^{h-2})}{D_h}.        \tag{13}
\]

Both have valuation pair (3,2). Thus the residual that decreases
during a constant-layer expansion can be replenished by changing
layers, even while both of its prime valuations remain fixed at all
states of an arbitrarily long finite realization of (3). Part (b)
then rules out the stated repair that records all two-burst centers.

The contradiction concerns an everywhere positive leading coefficient
on these exact arithmetic cells. It says nothing about a zero leading
coefficient there, or an occupation construction retaining growing
integer supports without the stated asymptotic form. The negative
rationals are used only for CRT; every contradicting inequality is
along one actual finite positive integer path.
