---
name: theory/models_computation/source_elimination/L13146_adjacent_one_block_minimum/_proof
title: "An adjacent native pair without a one-block response \u2014 proof"
desc: "An exact ordinary root cutoff proves a global one-block minimum while the adjacent state decreases in one native O step."
tags: []
sources: []
created: "2026-10-30T14:04:58Z"
updated: "2026-10-30T14:04:58Z"
---

# An adjacent native pair without a one-block response — proof

***

**Verification record.** Complete author argument with exact ordinary calculations. No external theorem or independent verification is used. Finite panels are not promoted to unrestricted conclusions.

## Ordinary input

Write

    P = 243*2^3940, H = 2^3501,
    u0 = 3^2479*((3^P-1)/2^3942) mod H,
    r = (-3+2^3500)*u0^(-1) mod H,  0<=r<H,
    t = r+H*((8-r)*H^(-1) mod9),
    N = 527+P*t, X = 2^N,
    n = (512X-1129)/729.

This defines one finite positive ordinary t, odd and 8 mod9; N has 7451
binary digits. Modular powering evaluates every needed residue without
materializing X or 3^N. Every quotient below retains its whole divisor.
This is neither the paid t*=7429+2^2048 nor a small reference specialization.

The native forward word OOOOEOOOEE, then N-1 odd steps, reaches
S_N=3^N-1 at clock N+9. The least compatible fractional-reference entry
gives the actual ordinary state

    y0 = (16384X-29567)/6561

at inverse clock N+14 from S_N. For inverse maps

    E(z)=2z,
    O(z)=(2z-1)/3, legal exactly at z=2 mod3,

a native word w from y0 ending at 0<q<n pays the original by

    T^(N+9)(n)=T^(N+14+length(w))(q).

A cut12 state from y0 lies at inverse clock N+26. All 35 states of this
complete layer are above n. Eleven are multiples of3 and cannot have any
later O step, even after any number of E steps. The remaining 24 are the
states used in the response tests. Omitting an already unpaid multiple of3
uses that elementary fact, not a speculative selector.

Represent an actual state by (A,B,k), meaning (A*X+B)/3^k. An E step sends
it to (2A,2B,k); a native O step sends it to (2A,2B-3^k,k+1). Every cut12
leading numerator is 2^26. To compute the state modulo3^d, first compute
its numerator modulo3^(k+d), check divisibility by3^k, and only then divide.
The evidence uses exactly this operation. No adic or reference state is
substituted for the ordinary original.

## Complete roots

Instead of demanding return to a fixed affine equality, first ask whether
a smaller left state can answer a right block by a no-larger endpoint.
Let a_v(z) be the least nonnegative a satisfying

    2^a*z = -1 mod3^v.

For a ternary unit z this exists uniquely modulo p_v=2*3^(v-1).
The order of2 modulo3^v is p_v: modulo3 it has order2, and recursively
v3(4^(3^j)-1)=j+1. The elementary binomial expansion at each step gives
this valuation. Consequently each root lifts by exactly one digit

    a_(v+1)=a_v+j*p_v,  j in {0,1,2}.

The least roots are nondecreasing. All admitted waits at fixed v are
exactly a_v+k*p_v, k>=0, and their endpoints strictly increase with k.
The whole block is native exactly when its full divisor holds, and then

    E^a O^v(z)+1 = 2^v*(2^a*z+1)/3^v.

The positive integral quotient proves positivity of all its prefixes.

## Exact adjacent minimum

The two actual cut12 states

    x=(2^26*X-131171006)/3^12,
    y=(2^26*X-130639565)/3^12=x+1

come respectively from y0 by EOEEOEEEOEOE and EOEEOEEEEEOO.
They satisfy x=1 mod3, y=2 mod3 and x>1. Therefore the legal right step

    O(y)=(2x+1)/3 < x

already poses an order-response challenge. Both x and O(y) exceed the
unchanged original n; this is a failed local cover, not a donor.

Every native one-block endpoint from x is at least x. Here is an exact
proof that avoids the broader endpoint-comparison routine. For a>=v>=1,

    E^a O^v(x)-x
      = ((2^(a+v)-3^v)*x + 2^v-3^v)/3^v >= 0.

Indeed it suffices to put a=v and x=1, when the numerator is
4^v+2^v-2*3^v>=0 by convexity (or the binomial expansion). Thus any
strict decrease requires a<v. Also x+1<2^(N+7), so the positive native
endpoint formula forces v<N+7. A decreasing block must satisfy

    a_v <= a < v < N+7.

The least roots for v=1,...,14 are

    1,5,5,41,149,473,473,1931,6305,6305,85037,85037,439331,2565095.

The complete root lift reaches a_4702>=N+7. For v<=13 the displayed
roots satisfy a_v>=v; for14<=v<4702 monotonicity and a_14=2565095 give
a_v>=v. For v>=4702 monotonicity gives a_v>=N+7, violating the necessary
bound. The exact terminal root, its period and N are in
the retained exact witness under the research evidence assets; the adjacent-minimum checker reconstructs all
lifts and checks the whole actual guard. Therefore no a>=0,v>=1 can
decrease x. Pure E words cannot decrease it either; the empty response
attains x. This is the exact minimum in the at-most-one-odd-block class.

This claim excludes an order-preserving receiver for the single right
O step when left responses have at most one O block. It excludes no
unrestricted two-block word, changing word, other source cut, or receiver
whose terminal-price property is weaker than x<=y.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/evidence/_index|The evidence reconstructs the whole native prefix, least roots and finite-to-unrestricted cutoff]].
