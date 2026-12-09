---
name: theory/g1_tower/L12574_unbounded_selected_cap_exchange/_proof
title: Unbounded selected cost of one cap exchange — argument
desc: |
  A complete literal positive-integer family has unbounded one-slot selected distortion even when every head and source value may change.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-12-09T08:21:53Z
---

# Unbounded selected cost of one cap exchange — argument

***

This proves [[theory/g1_tower/L12574_unbounded_selected_cap_exchange/_index|L12574]] at author standing. All displayed finite prices concern the complete coefficient arrays and the original source.

Put rho=2/3, d=m-1 and N=2m-2. For an integer series F=sum c_k z^k, write s_k=[z^k]F^2. The native lattice Lambda_m consists of integral A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^N). Its full weighted norm is sum_(j,a)|P_j[a]|rho^a. For an integer C put I_m(A)=3^(m-1)A(rho,-C). A form is selected when this value is nonzero; an absent selected minimum is infinity.

**Proved counterexample, with every source value free.** For an integer t>=2 put

    H=2^(2t), b=2^t-1, a=H-1,
    F=a+Hb z^2+H(b+1)z^3+O(z^4).                  (P2)

These are complete literal coefficients. The finite word

    0^(2t) 11 0^t 1 0 1

has exactly this prefix. Choose any ordinary positive integer realizer of that
word and keep its C=x0+1 unchanged on both sides of the exchange. Both selected
minima below are finite.

Such positive realizers exist for every t. Inductively a fixed parity prefix
of length j is one residue class modulo 2^j. Its two lifts modulo 2^(j+1)
have jth states differing by the odd integer 3^O, where O is the prefix odd
count, so exactly one lift has either prescribed next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The resulting
finite residue class contains ordinary positive integers.

At contact N=4 the old caps (3,1,0) contain

    L=X-a-Hb z^2-H(b+1)z^3,
    ||L||=H(35+20b)/27,
    L(rho,-C)=-C-F_<4(rho)<0.                     (P3)

Now take ANY integral form at the new caps (2,1,1). Put
S=P1+2aP2. Its entire z^3 contact equation is

    H(b+1)S0+Hb S1=0.

Since gcd(b,b+1)=1, S0=b h and S1=-(b+1)h for an integer h. The z^2
equation gives P0[2]=-Hb^2 h. If h!=0, therefore,

    ||A|| >= rho^2 H b^2.                         (P4)

If h=0, then S=0, and the lower contact equations give exactly
A=P2(X-a)^2. A nonzero integral P2 of degree at most one has norm at least
rho, so ||A||>=rho H^2. Because H=(b+1)^2, the smaller of these lower bounds
is rho^2 H b^2. Thus (P4) holds for EVERY nonzero form in the full new
lattice, and hence for every selected form. Conversely z(X-a)^2 is a native
form of contact at least five and nonzero original value rho(C+a)^2. Hence

    mu_new/mu_old >= 12b^2/(35+20b) -> infinity.    (P5)

No constant head, image generator, prescribed valuation, coefficient pool, or
source-value class was frozen in this proof. Integral saturation is already
included because the bound applies to every integer solution of the complete
contact equations. The cases t=2,3,5,8 are replayed from their actual positive
integer realizers by [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]]; at t=8 the lower ratio is
156060/1027 >151.9.

**Scope and repair.** This disproves a source-independent bounded factor for a
single exchange. It does not disprove an H1 block estimate with its complete
mass allowance: the real mass in (P2) grows with t, and the positive realizers
also change with t. It is not a cofinal counterexample for one C. The block repair starts with a fully priced positive square and charges a whole block,
instead of multiplying an unjustified uniform local factor.
