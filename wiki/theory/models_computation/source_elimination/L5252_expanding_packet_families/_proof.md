---
name: theory/models_computation/source_elimination/L5252_expanding_packet_families/_proof
desc: "Literal ternary-power families defeat each fixed return catalogue and first-exit payment."
tags: []
sources: []
created: 2026-10-26T17:30:00Z
updated: 2026-10-26T17:48:53Z
---

# theory/models_computation/source_elimination/L5252_expanding_packet_families/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252 at tier 0]]. No independent verification or conjecture-level conclusion is asserted.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd n,
write n+1=2^k 3^s v for each positive odd integer n, with gcd(v,6)=1,
and set pi(n)=(k+s,v). Put o=(1,1),
X={(j,v):j>=1,v>=1,gcd(v,6)=1} minus o, and

    Q(j,v)=pi(oddpart(3^j v-1)),   rho(j,v)=2^j v.

The fiber of (j,v) is {2^i 3^(j-i)v-1:1<=i<=j}; rho is its smallest
member plus one. Let L be Q pushforward killed at o, with delta_o=0,
and fix a(j,v)=2^(-j)v^(-2). Write A={j=1},
B={j>=2,3^j v=1 mod4}, D={j>=2,3^j v=3 mod4}.
For the displayed fiber member, i successive odd steps give 3^j v-1;
removing its powers of two gives the same burst endpoint for every i.
These are positive integer fibers, not arbitrary symbolic words.

Use the catalogue and R_* from [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 the finite-stage construction]].

## Every fixed depth leaves positive sources

The induced-spike calculation of
[[theory/models_computation/sparse_transport/L5151_core_return_clock/_index|L5151]]
gives one infinite obstruction when r=37 mod96.
At x=(r,1), the incoming D test has J=1, while

    R_*x=(2,(3^(r+1)+7)/32),
    rho(R_*x)/rho(x)=(3^(r+1)+7)/(8*2^r)>1.

The j=3 calibration is absent. Thus the K=1 catalogue leaves x unchanged.
This is an infinite progression, not just the example r=37.

A stronger construction defeats every fixed K. Choose an odd positive d
satisfying

    3^d=-5 mod 2^(3(K+2)),                              (8)

and put n=3^d, x=pi(n). Such exponents form a nonempty infinite progression.
The identity v2(3^(2^s)-1)=s+2 holds for s>=1: the base is 3^2-1=8,
and each next factorization adds 3^(2^s)+1, whose binary valuation is one.
Hence 3^(2^(m-2))=1+2^m mod2^(m+1) for m>=3. Starting from exponent
one modulo eight, adding 2^(m-2) toggles exactly the next binary bit.
This uniquely lifts each target residue 3 mod8 through every finite modulus,
while keeping the exponent odd. In particular (8)
has a unique odd solution modulo 2^(3(K+2)-2).

For 0<=t<=K put n_t=9^t(n+5)/8^t-5. These are actual positive odd
integers. Their first K complete bursts have literal word OOE.
For t<=K, n_t+1 has binary valuation exactly 2, is prime to 3, and its
primitive unit is 3 mod4. Hence

    x_t=pi(n_t)=(2,(n_t+1)/4) lies in D,
    R_*x_t=Qx_t=x_(t+1) for t<K,
    rho(x_(t+1))>rho(x_t).

The starting inverse-D leg is absent because 2n+1=1 mod3. The calibration
requires j=3 and is absent. The K catalogue leaves x fixed.
[[theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_index|L5251 proves]]
that allowing ALL smaller direct Q predecessors at x
does not repair this starting state either.

Its original atom is 4/(3^d+1)^2. The exponent depends on K. These bounds
do not refute ||b_K|| tending to zero; they refute completeness of any one
fixed-depth catalogue of the stated kind.

## A full packet and its first return still expand

Consider consuming the entire OOE packet. Let
s=v2(3^d+5), C=(3^d+5)/2^s and l=floor((s-1)/3). Its initial l complete
OOE bursts end at

    n_l=2^e 9^l C-5, e=s-3l in {1,2,3}.                (9)

Before this endpoint the remaining binary reserve is at least four:
each burst has exactly two odd letters and one even letter. At (9) the
valuation pattern changes. Consuming a finite reserve alone does not
pay the accumulated real expansion.

An infinite counterfamily to first-return payment is explicit.
Fix l>=3, set s=3l+1, and require

    C=31*9^(-l) mod32,
    3^d=2^s C-5.

Impose the latter equality modulo 2^(s+5) and lift the odd exponent by the preceding binary lift. Every positive
exponent in this nonempty progression gives an odd positive C with that residue and exact s. Put U=9^l C; then
U=31 mod32 and 3 divides U.

After l OOE bursts, the value 2U-5 is an A state. Its next complete burst
ends at

    m=(3U-7)/2,
    y=pi(m)=(2,(3U-5)/8) in D.

The last OOE burst and this A step form one induced return, so R_*^l(x)=y.
Earlier induced returns all expanded. At this exit,

    rho(y)/rho(x)
      =(3*9^l C-5)/(2*(2^(3l+1)C-4)) >1,              (10)

because 3*9^l>2^(3l+2) for l>=3. The asymptotic ratio is
(3/4)(9/8)^l. The incoming-D test at y has N=3(U-2), with exact ternary
valuation 1. The elementary inverse fold is unavailable at the exit too.
This is a literal positive integer family, not freely chosen successive
2-adic centers.

The first tests reconstruct l=3,d=5643 and l=4,d=50443. Their asymptotic
ratios are 2187/2048 and 19683/16384; the actual ratios exceed one.
Exact large integers suffice; no large trajectory census is needed.

The exponent varies with the chosen guard or depth. No fixed bad orbit
is obtained, and no failure of residual extinction follows. In particular,
the nominal source weight at an expanded endpoint cannot replace the mass
carried from the original source. These exact plus-three packet identities
are not asserted for either control map; legitimate coalescences on any
control cycle preserve its original positive mass.
