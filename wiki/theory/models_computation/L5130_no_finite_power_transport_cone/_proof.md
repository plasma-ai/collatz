---
name: theory/models_computation/L5130_no_finite_power_transport_cone/_proof
title: "Proof of L5130"
desc: "Two integral path families force incompatible decay exponents, including after a residue-five refinement and exact lowest-layer elimination."
tags: []
sources: []
created: 2026-10-26T08:49:54Z
updated: 2026-10-26T08:49:54Z
---

# Proof of L5130

## Exact quotient and first return

For n+1=2^k3^s v, the first k shortcut steps are odd and yield
3^(k+s)v-1. Removing all factors of two gives the complete-burst
successor. Thus the j states represented by

\[
n_i=2^i3^{j-i}v-1,\qquad 1\le i\le j,
\]

have the same actual successor, and Q is an exact quotient of integer
bursts. The root o has the singleton fiber {1}.

The fiber of (1,v) is {2v-1}. For v>1 its next odd integer is at most
(3v-1)/2<2v-1. Therefore a sequence of consecutive nonterminal j=1
states strictly decreases its positive integer representatives. Such a
sequence is finite. Starting in H, one therefore either returns to H
or reaches o after finitely many steps. This proves that F is defined
without assuming the Collatz conjecture.

## Lifting identities

For t odd, the expansion (1+8)^t-1 has 2-adic valuation 3. Squaring
1+2^r c, with r>=3 and c odd, raises the valuation of its difference
from 1 by one. Factoring t into its odd part and its power of two gives

\[
v_2(9^t-1)=3+v_2(t),\qquad
v_2(3^n-1)=2+v_2(n)\quad(n\text{ even}).
\]

For odd n, v_2(3^n-1)=1. Likewise the expansion (1+3)^t-1 for t
coprime to 3, followed by cubing, proves

\[
v_3(4^t-1)=1+v_3(t).
\]

These are direct valuation calculations; no orbit hypothesis is involved.

## The outward family

For j=3 modulo 16, put

\[
U_j=\frac{3^j+1}{4},\qquad
V_j=\frac{3^{j+1}+15}{96}.
\]

Then the exact path is

\[
(j,1)\longrightarrow(1,U_j)\longrightarrow(2,V_j). \tag{1}
\]

Indeed the first odd successor is (3^j-1)/2. Its value plus one has
2-adic valuation 1 and 3-adic valuation 0, giving (1,U_j).
For the next step, 3U_j-1=(3^(j+1)-1)/4. The lifting identity gives
v_2(3^(j+1)-1)=4, so its odd part is (3^(j+1)-1)/16.
Since 3^(j+1)=17 modulo 64, this odd part plus one has 2-adic valuation
1. Its numerator 3^(j+1)+15 has 3-adic valuation 1. Hence its quotient
address is (2,V_j). All units in (1) are positive, odd and coprime to 3.
There is precisely one intervening lowest-layer state, so (1) is one
F edge from (j,1) to (2,V_j).

For the residue refinement restrict further to j=19 modulo 128. Then

\[
(j,1)\longrightarrow(1,U_j)\longrightarrow(2,V_j)
\longrightarrow(2,W_j),\qquad
W_j=\frac{3^{j+2}+77}{256}. \tag{2}
\]

To check the third edge, the lifting identity gives 3^128=1 modulo 512.
Together with divisibility by 3, this fixes 3^(j+1) modulo 1536.
The base value satisfies 3^20=1425 modulo 1536, whence V_j=15 modulo
16. Thus 9V_j-1 has 2-adic valuation 1, and
(9V_j+1)/2 has 2-adic valuation 2 and 3-adic valuation 0. Its unit is
(9V_j+1)/8=W_j. This proves (2), including primitivity of W_j.

Also j+1 is divisible by 4, so V_j=1 modulo 5 and W_j=0 modulo 5.
The base path is

\[
(19,1)\longrightarrow(1,290565367)
\longrightarrow(2,36320671)\longrightarrow(2,40860755).
\]

It is realized by the positive odd integer 2^19-1 and its actual bursts.
In the F dynamics, (2) is a two-edge path.

## The inward family

For h=5 or 11 modulo 18, put

\[
Z_h=\frac{2^{h+1}-1}{9}.
\]

Since (h+1)/2 is divisible by 3 and not by 9, the lifting identity
gives v_3(2^(h+1)-1)=2. Thus Z_h is a positive unit coprime to 6.
The identity 9Z_h-1=2(2^h-1) proves

\[
Q(2,Z_h)=(h,1). \tag{3}
\]

This is already an F edge. Restricting to h=11 modulo 36 makes h+1
divisible by 4, and hence Z_h=0 modulo 5.

## Contradiction for the refined cones

Let beta_1 be the least beta exponent in the profile for v=1 modulo 5,
and p_0 the least p exponent in the profile for v=0 modulo 5.
Finiteness and positivity of the sums, together with the comparison
constants in the statement, give

\[
b(j,1)\asymp 2^{-\beta_1 j},\qquad
b(2,v)\asymp v^{-p_0}\quad(v=0\bmod5), \tag{4}
\]

where all comparison constants are independent of the displayed variable.

If Lb<=K b, each surviving edge y to x satisfies b(y)<=K b(x).
Applying this to the three edges in (2) gives
b(j,1)<=K^3 b(2,W_j). If Bb<=K b, its two edges instead give
b(j,1)<=K^2 b(2,W_j). Because W_j is comparable to 3^j, (4) forces

\[
\beta_1\ge p_0\log_2 3. \tag{5}
\]

Applying either proposed bound to (3), with h=11 modulo 36, gives
b(2,Z_h)<=K b(h,1). Since Z_h is comparable to 2^h, it forces

\[
\beta_1\le p_0. \tag{6}
\]

The strict inequality log_2 3>1 and p_0>0 make (5) and (6)
incompatible. This proves both assertions.

For a single common profile the simpler paths (1) and (3) already suffice:
they force beta_min>=p_min log_2 3 and beta_min<=p_min. Those simpler
paths have disjoint unit residues at their j=2 endpoints: (1) gives
V_j=1 modulo 5, whereas (3) uses Z_h=0 or 2 modulo 5. Path (2) is
what defeats the proposed repair assigning different exponents to these
classes. No assertion that the witness families form one infinite orbit
is needed or made.

## Scope of the contradiction

The witnesses disprove closure of an entire positive cone under a fixed
finite transport factor. They do not show divergence for the particular
source 2^(-j)v^(-2). For that source one must track which atoms reach
which states, with their actual masses and times. Replacing those supports
by every function bounded by b is the hypothesis refuted here.
