---
name: theory/g2_divergence/L13005_canonical_native_endpoint_prices/_proof
title: "Proof of L13005"
desc: "Complete author-recorded proof of L13005, with the finite and source-conditioned scopes separated."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:18:36Z
---

# Proof of L13005

***

The two primitive ratio coordinates are R=2^L y/G and S=3^O x/G. The exact
common content is

    G=2^min(r,L+r') 3^min(O+h,h') gcd(a,b).

Their nonnative parts are b/g and a/g. The primitive defect is C/G.
The complete local price is(G/2^L)non6(RS(R-S)), proving the general formula.

Suppose the interval contains an odd step. Its first odd step occurs after
exactly r initial halvings, so L>r. After that step no value is divisible by3,
and h'=0. The affine carry is a sum of positive terms, whose first term is
2^r3^(O-1); every later term has a higher binary valuation. Its last term is
nonzero modulo3, while earlier terms are divisible by3. Therefore

    v2(C)=r, 3 does not divide C, C>=2^r3^(O-1).

Now G=2^r g and C/G is prime to6. Substitution gives
Jstar=abC/(2^L g^2) and the stated lower bound. The all-even case is not
included in this simplification; the general formula still applies when
C!=0, while an actual all-even interval has C=0 and gives no distinct pair.

For the witness put v=(2^54-1)/81=222399981598543 and n=85v. Its actual prefix
is110110 and sends n to Y=85*2^48, with64Y=81n+85. The originals q=n and
q'=85*2^54/81 give at cut6

    y=81n/64=Y-85/64, y'=Y,
    q'/q=2^54/(2^54-1), Jstar=n/64,
    leadings=(64,1), terminal leading at7=1.

The integer checks in the entry point verify every displayed body and price
inequality. The incoming divisor is v, which divides the same incoming
numerator; the output introduces no new nonnative prime. After cut6 the orbit
halves48 times to85, goes to128, then halves to1. Every future odd run has
length at most2, so the source is full-pd depth2 and has H2. Both endpoints
are prime to3 and gcd(n,Y)=85. The preimage(4n-1)/3 goes to2n and then n,
so the example also occurs after an earlier odd step.

The relevant native approximation is the convergent v/1 of2^54/81, with next
quotient81. It is not an approximation of the raw multiplier81/64 by Y/n.
For example the raw-gcd requirement

    85^2>81*(81/64)*n/3=41343044579261150985/64

is false while the pair is completely paid. Native endpoint factors cannot
be removed from a necessary price condition.

In a3-free tail, if the incoming canonical value3^O x/2^L is at least y/2
and the price is <=y^(15/16), the correct necessary consequence is

    g^2>=b*y^(1/16)/6,

where b is the odd part of y. Replacing b by y is invalid. On a least divergent
H2 source, b is an actual halving descendant and is at least the least source,
but no sufficient common-divisor selection follows from that observation.

The entry point also tests direct insertion from the fixed qB of
[[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/_index|the supported adaptive example]]
into each canonical zero/plus-one birth at s<=u,105<=u<=148, paying u+1.
The11220 indexed comparisons include10986 paying both bodies and the terminal,
but none meets either price bound. The minimum Jstar/X lies strictly between
2^158 and2^159. Three unchanged-prefix noncanonical controls pass. This is a
finite direct-insertion failure, not an exclusion of native rescaling or
longer blocks.

The corrected formula and its small actual-orbit controls use one positive
integer for each orbit. The arithmetic has native-five analogues; no orbit
exclusion follows from it. Positivity of the affine carry is essential to the
stated lower bound and is not a signed-three argument.
