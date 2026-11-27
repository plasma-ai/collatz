---
name: theory/models_computation/sparse_transport/L5165_mixed_cycle_prefix_compressor/_proof
title: "Proof: exact mixed-prime cycle-prefix compression"
desc: "Dyadic prefix agreement, the integrality bound and exhaustive positive inverse realization."
tags: []
sources: []
created: 2026-10-26T21:30:00Z
updated: 2026-10-26T21:30:00Z
---

# Proof: exact mixed-prime cycle-prefix compression

***

Parity of a rational with odd denominator is parity of its numerator in
lowest terms. The shortcut operations preserve odd denominators on
their actual parity branches. Initially y-(-c0)=2^L v/3^i has binary
valuation L. If two such inputs have equal parity, their next difference
is their difference times either 1/2 or 3/2. Induction gives agreement
for the first L letters, with difference valuation L-r before letter r.
Also T(-z)=-S(z) on the actual branches. Consequently, if the word has
q odd letters and S^L(c0)=c, then

\[
T^L(y)+c=3^{q-i}v.
\tag{1}
\]

The left side is integral. Since 3 does not divide v, q>=i.
Writing q0=q-i, the bound q<=L gives 0<=q0<=j-k-i<=j-1.
H takes exactly j initial odd letters and T^j H=3^jv-1, proving
the residual pair formula. The fifteen phases are

\[
1;\qquad 5,7,10;\qquad
17,25,37,55,82,41,61,91,136,68,34.
\tag{2}
\]

Direct S substitution checks their three cycles. No assertion about
other S orbits is needed. There are at most j choices of q0 per phase.

Conversely fix a residual pair with Y>0. The only positive inverse
branches are I_E(n)=2n and I_O(n)=(2n-1)/3 when n=2 modulo 3.
The latter is then positive and odd. Thus enumerating their words of
length L with q=q0+i odd letters is exhaustive and literal. Write the
forward word's affine formula as (3^q y+D)/2^L, with D>=0.
At endpoint Y=3^q0 v-c it gives

\[
c_0=\frac{2^L v}{3^i}-y
    =\frac{2^L c+D}{3^q}>0.
\tag{3}
\]

Its denominator is exactly 3^i, because y is integral and v is a
ternary unit. The same binary comparison proves its S word equals the
literal T word from y and ends at c. Alternatively all inverse S
branches, 2z and (2z+1)/3, are positive. The bounds on k and i follow
from q0+i<=L, so no free parameter has been cut off. Filtering for
odd y gives exactly the grammar in the statement, including L=0.

## Actual pair evolution and the limit of a class test

For X=A Y+B and actual parity bits e_X,e_Y, the next pair is

\[
A'=3^{e_X-e_Y}A,\qquad
B'=\frac{3^{e_X}B+e_X-A'e_Y}{2}.
\tag{4}
\]

A slope-matched class merger requires A=1,B=0. At a prior aligned
clock a<j, H has taken a odd letters whereas the companion has at
most a-k, and its initial ternary denominator contributes i more to
the slope difference. Thus a class merger cannot precede clock j.
Equation (4) then tests every possible class merger at this fixed lag
in any specified finite suffix. An isolated numerical equality with
A unequal to one is a different event; the class test does not exclude it.

For the explicit odd-depth subfamily choose odd d<j,
c0=(2^d+1)/3 and y=2^(j-1)v-c0. The word is
O E^(d-1) O^(j-1-d). Its first letter sends the shadow to 2^(d-1),
the next d-1 letters send it to 1, and all remaining letters fix 1.
Equation (1) gives T^(j-1)y=3^(j-d)v-1. Its offset is
beta_d=2c0-1=(2^(d+1)-1)/3 and its residual pair has
A=3^d,B=3^d-1. At y=29,d=3 the literal prefix begins OEE;
the native 3x-1 and 5x+1 images, 43 and 73, violate its second letter.

## A carry obstruction with an exact exit phase

If A=3^h, h>=0, and B is an integer <=-1, equation (4) keeps B
integral and negative while h' remains nonnegative. For parity pairs
00,11,10,01 the respective carries are

\[
\frac B2,\quad\frac{3B+1-3^h}{2},\quad
\frac{3B+1}{2},\quad\frac{B-3^{h-1}}2.
\tag{5}
\]

Equal parities force B even; opposite parities force B odd. These
facts give B'<=-1 in every allowed case. This region cannot reach
(h,B)=(0,0) without leaving h>=0. It does not exclude intersections
at other clock lags or numerical intersections with A unequal to one.

For h>=0,r>=1 and positive odd z, the pair
X=3^h2^r z-1,Y=2^r z has r consecutive (O,E) letters, with carry
-1 throughout. It ends at X=3^(h+r)z-1,Y=z. The next pair letter is
(E,O), giving exponent h+r-1 and carry -(1+3^(h+r-1))/2.
Thus the exponent can grow arbitrarily during one mismatch phase.
Its finite binary fuel is explicit, but no decrease across arbitrary
re-entry is proved. This identity and the finite cycle compressor
therefore supply no global decreasing rank or occupation estimate.
