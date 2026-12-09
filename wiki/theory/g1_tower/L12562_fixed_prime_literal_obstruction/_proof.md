---
name: theory/g1_tower/L12562_fixed_prime_literal_obstruction/_proof
desc: |
  A complete constant-even-block formal H1 source defeats any prescribed finite portfolio of raw nonsquare-discriminant prime classes.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L12562_fixed_prime_literal_obstruction/_proof

***

## Complete word and formal H1

Start with L even steps, then 2 odd steps, L even steps, 3 odd
steps, L even steps, 4 odd steps, and so on. Before the j-th even
block the total odd count is R_j=j(j+3)/2 and the even count is Lj.
Its FULL deposit is (2^L-1)2^(Lj), never a shortened digit.

A finite parity word has one residue class modulo 2^T. Inductively,
after T steps the affine iterate has odd numerator slope and
denominator 2^T, so the two lifts modulo 2^(T+1) give the two next
parities. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The compatible residues define a 2-adic input for the
infinite word. No ordinary positive integer realization is asserted.

The depth d_t=v2(x_t+1) is the number of upcoming consecutive odd
steps, zero on even states. At the odd-run anchor after block j
it is j+2. Any time in this block/run with depth at most B is at
most B+L steps before the next relevant odd-run anchor, whose depth
is at least j+2. The difference of potentials 3d-2t is at least

    3(j+2)-5B-2L,

tending to infinity. That shallow time is eventually not
present-dominated. Time grows quadratically in j and depth at most
linearly, so the potential tends to minus infinity. Every future
maximum is attained, giving present-dominated times beyond every
fixed time. Their depths tend to infinity: the full formal H1
condition. Consecutive real deposit masses have ratio
2^L(2/3)^(j+2), eventually bounded strictly below one. Their sum converges.

## Entire raw image

The normal lattice consists of integral A=P0+P1 X+P2 X^2 with
deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^(2m-2)). Its raw
point image is Phi_m(A)=3^(m-1)(P0(2/3),P1(2/3),P2(2/3)).

Fermat's elementary congruence gives 2^L=1 modulo every p in S.
Thus F=0 modulo p. Low contact forces P0=0 modulo p coefficientwise,
since its degrees are all below 2m-2. Therefore Phi_m(A)=(0,b,c)
modulo p and b^2-4ac=b^2 for EVERY integral form. For p=3 the
cleared first coordinate is still zero, although 3 is not invertible.
For p=5 normalization by 2^m is invertible, so a class with first
coordinate 4 is absent at every order.

This is only a RAW level-one obstruction. Complete image-content
division, a higher valuation or another prime may recover a guard.
For L=4, [[theory/g1_tower/L12563_selected_regeneration_certificates/_index|prime-seven certificates]]
construct escaping forms at m=33 and 43. The fixed-positive-integer
actual-H1 supplier remains open.
