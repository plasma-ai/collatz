---
name: research/g2_original_source_carry/adjacent_completion
title: Adjacent completions and the exact common-future multiplier
desc: Finite half-source identities separate a completed-coordinate equality from the still-open signed-rate or joining implication.
tags: []
sources: []
created: 2026-10-28T02:30:00Z
updated: 2026-10-28T02:30:00Z
---

# Adjacent completions and the exact common-future multiplier

***

These are author-derived consequences of
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676's normalized completion on divergent positive integers]],
not an injectivity theorem. They are a parallel input to the
[[research/g2_original_source_carry/_index|fixed-original source sketch]].

For odd n>=3 let h=(n-1)/2, X_t=T^(t+1)n and Y_t=T^t h.
Write P_n=3^s_n(t+1)/2^(t+1), P_h=3^s_h(t)/2^t,
a=s_n(t+1)-s_h(t), p=3^max(a,0), q=3^max(-a,0), and
K_n=(X_t+1)/P_n, K_h=(Y_t+1)/P_h. Exact finite identities are

    3^a=2*(X_t+1)*K_h/((Y_t+1)*K_n),
    q*(X_t+1)-p*(Y_t+1)=p*(Y_t+1)*(K_n/(2K_h)-1),
    K_(n-1)(t+1)=2K_h(t).

In the unshifted normalization put Q_t=X_t/P_n-2Y_t/P_h. Then

    R_t=|q X_t-p Y_t|/3^|a|=min(P_n,P_h/2)*|Q_t|,
    Q_0=4/3,
    Q_(t+1)-Q_t=[X_t odd]/(3P_n)-2[Y_t odd]/(3P_h).

All follow by one affine step; 5940 finite clocks supply an exact replay.
If both positive integer orbits diverge, L4676 gives finite positive
completions and P_n,P_h tending to infinity. Thus

    Q_t -> Delta=Lambda(n)-2Lambda(h)=Lambda(n)-Lambda(n-1).

If Delta is nonzero, eventually

    R_t >= |Delta|/2 * min(X_t/Lambda(n),Y_t/(2Lambda(h))) -> infinity.

If Delta=0, Q_t is minus the sum of its future signed increments.
At a>=0 this gives, with tail_Z the sum of 1/Z over future odd states,

    R_t <= (Y_t/(2h)) *
           ((Lambda(n)/3)*tail_X+(2Lambda(h)/3)*tail_Y).

Here P_h<=Y_t/h and 1/P_n<=Lambda(n)/X_t, with the analogous h bound.
The implication from bounded prices to Delta=0 is one-way. It supplies
neither the equality nor the signed tail rate required for bounded prices.

## Actual common futures

For every divergent positive integer and any fixed clock r,

    Lambda(T^r n)=P_n(r)*Lambda(n).

It follows by removing the finite prefix from the normalized limit.
If T^r n=T^s m, then

    Lambda(m)/Lambda(n)=P_n(r)/P_m(s)
                       =2^(s-r)*3^(s_n(r)-s_m(s)).

In particular, equality of two finite positive completions and an actual
common future force r=s and equal odd counts, by unique factorization.
This is a necessary condition on a common future, not its converse.
The adjacent cylinder n=8u+5 has an exact balanced join:
T^3(n)=T^3(n-1)=3u+2, with words 100 and 001 and one odd step each.
If this common tail were divergent, its completions would indeed agree.
No divergent instance is claimed.

The open question is whether adjacent ordinary positive divergent originals
can have Lambda(n)=Lambda(n-1) without a common future. The available
unsigned reciprocal bound does not resolve it: even at a favorable future
floor equal to the present height, it leaves an error of order height^(39/40),
which is larger than the integer spacing. Rationality of the slopes and
sublinear relative error do not force an integer carry to vanish.
No sign, separation, or joining theorem is obtained by passing to the limit.

## Native controls and their exact scope

For 5x+1 the natural coordinate is 3x+1. The ordinary x+1 coordinate
does not have the ternary positive-deposit recurrence. When finite positive
quinary completions and multiplier growth are separately available, a
common future gives the analogous multiplier with five in place of three.
The exact path T_5^6(11)=23 has three odd steps. Hence the pair (23,11)
joins, and conditionally

    Lambda_5(23)/(2Lambda_5(11))=125/128,

not one. A common future by itself does not give the half-source equality.

For (37,18),(45,22),(85,42),(91,45),(95,47), exact positive traces of
length 5000 have no intersection and no repeated value. These are finite observations. They establish
neither divergence, eventual nonintersection, finite completion nor a
nonzero infinite difference. L6000's ternary compression is not available
for multiplier five.

For the signed ternary map, the different positive native cycles through
1,5,17 have homogeneous period multipliers 3/2,9/8,2187/2048.
Their normalized coordinates therefore tend to zero, without a common
future. In particular the adjacent signed originals 5 and 4 go to
different cycles and both have limit zero. This defeats injectivity for
an unrestricted completion function.
The posed adjacent question requires positive divergent originals for
the positive map, where L4676 makes the limit strictly positive; those
conditions cannot be removed using this control.


The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|exact finite identity and control evidence]]
retains the complete finite test ranges. The required integer-scale signed
separation remains open; an unsigned reciprocal estimate does not supply it.
