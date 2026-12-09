---
name: theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_proof
desc: A source reserve and binomial counting pay the extreme first-word region without resampling the second block.
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_proof

***

## Explicit carry corollary

For a block starting at y of height H with t edges, the sharp carry
formula of L9733 gives

\[
C\le 3^{t-1}+2^{H-t+2}(3^{t-1}-2^{t-1}),\qquad
\delta=\frac{C}{3^t y}<\frac1{3y}+\frac4{3\,2^t}.
\]

For completeness, each proper sum A_i<=H-t+1+i for 1<=i<t, since
the remaining proper edges each use at least one bit. Summing the carry
terms gives the formula. This is the existing clock bound, not a new
independence property.

Suppose a block starts at y>=x and ends at least x, where x>=2^71.
It does not absorb. Its clock and the weaker C<3^t y/2 give
x<=B(y)<(3/2)3^t. Since 3^45<2^72, necessarily t>=45. Thus

\[
0<\delta<\frac1{3\,2^{71}}+\frac4{3\,2^{45}}<2^{-44}=\epsilon.
\]

This includes blocks contracting their own start. On J surviving blocks,
the full cumulative affine identity gives exactly

\[
1+\frac{C_{\mathrm{total}}}{3^T x}
=\prod_{i=1}^{J}(1+\delta_i)
<(1+2^{-44})^{32}<1+2^{-38}.
\]

The final comparison follows by cross-multiplying
(2^44+1)^32<(2^38+1)2^(44*32-38). No internal-iterate lower bound is
used. The same source x appears in every factor and in the conclusion.

## Worst-case two-block weight

Let L=log2(3)<8/5. Take a source contributing to the stated sum,
write y=B(x), z=B(y), and let k count its first h shortcut odd bits.
The first block has t_1<=k+1 and A_1>=h+1. Therefore

\[
y<(1+\epsilon)3^{k+1}.
\]

For the second block of height H, t_2<=H+1 and A_2>=H+1. Hence

\[
z<(1+\epsilon)(3/2)^{H+1}y
\le (3/2)(1+\epsilon)y^L.
\]

Consequently

\[
\sqrt{z/x}
<\sqrt{3/2}(1+\epsilon)^{(1+L)/2}3^{L/2}
  3^{Lk/2}2^{-h/2}
<4\,2^{(32/25)k-h/2}.
\]

Indeed sqrt(3/2)<5/4, 3^(L/2)<3^(4/5)<5/2,
25(1+epsilon)^2<32, and 3^5<2^8. The per-source bound is at most
4*2^(39h/50) because k<=h.

## Count the extreme words

The initial parity bijection is native. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The number of words with
k>=99h/100 is at most

\[
\sum_{0\le\ell\le h/100}\binom h\ell
\le 128^{h/100}(129/128)^h <2^{h/10}.
\]

The middle comparison weights each term by 128^-ell and uses the
binomial identity. The last follows from 129^100<8*128^100. Fixing
the first bit to one can only reduce the count. Multiplying by the
per-source bound proves the sum is less than 4*2^(22h/25).

The desired half-budget comparison is equivalent to

\[
(144/49)^{25}<2^{3h}(29/30)^{50h}.
\]

At h=71, its exact integer form is
144^25*30^3550<49^25*2^213*29^3550. The right side grows with h
because 8*29^50>30^50. These integer inequalities complete the proof
for every h>=71.

## Remaining region and scope

On a first-boundary survivor, the same reserve gives
B(x)/x<(1+2^-44)3^(k+1)/2^(h+1). Thus the region
(2^44+1)3^(k+1)<=2^(h+45) has no such survivor. Between that empty
region and k>=99h/100 lies an unresolved native incidence problem.

The carry bound alone also applies, with the appropriate signed formula,
to the native controls. The count/growth comparison above specifically
uses the multiplier 3. It does not show that every source descends;
the 3x-1 cycles invalidate the ordinary convergence base needed by the
separate high-height completion route, and the 5x+1 moment does not
decay. All claimed weights use actual integer endpoints and their full
positive carry, rather than separately chosen lifts.
