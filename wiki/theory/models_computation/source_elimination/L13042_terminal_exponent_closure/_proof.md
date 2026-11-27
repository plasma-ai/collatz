---
name: theory/models_computation/source_elimination/L13042_terminal_exponent_closure/_proof
title: "Finite exact closure for a fixed terminal inverse block: proof"
desc: "Positive integer price forces 1<=s<v<N; monotone least ternary exponents can certify the exclusion of every remaining terminal inverse length."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Finite exact closure for a fixed terminal inverse block: proof

***

[[theory/models_computation/source_elimination/L13042_terminal_exponent_closure/_index|The claim card fixes the exact statement and its dependency roles]].

This is an author-recorded exact decision criterion, not a theorem
forcing an affordable continuation to exist.

Fix positive ordinary integers N,n,y with n+1<2^N and y>=n+1.
For the inverse terminal block E^s O^v, s>=1 and v>=0, the full
native guard and final price are

    3^v | 2^s*y+1,
    q+1=2^v*(2^s*y+1)/3^v.                             (1)

The integer quotient is positive. Hence q<n forces 2^v<=q+1<n+1<2^N,
so v<N. If s>=v, then

    q+1>=(4/3)^v*y+(2/3)^v>y>=n+1.

Thus every payer has1<=s<v<N. This includes the exclusion of v=0.

If3 divides y, no v>=1 satisfies the guard. Otherwise2 has order
M_v=2*3^(v-1) modulo 3^v. Indeed the binomial induction gives
v3(4^(3^k)-1)=k+1, and reduction modulo 3 supplies the factor2.
Let a_v in{1,...,M_v} be the unique least positive exponent solving
2^a_v*y=-1 modulo 3^v. Every admissible positive s is a_v+j*M_v,
j>=0. For fixed v, (1) is strictly increasing in s. Consequently
there is an affordable terminal word if and only if some1<=v<N has
a_v<v and the exact price at s=a_v is below n+1.

The next positive representatives are a_v+t*M_v for t=0,1,2, and
exactly one lifts the congruence modulo 3^(v+1). Thus a_(v+1)>=a_v.
This remains true at residue0: its least positive representative is
M_v, whose lifts are M_v,2M_v,3M_v, not 0,M_v,2M_v.

If a_V>=N at one attained precision V<N, all later precisions v<N
have s>=a_v>=N>v, while v>=N cannot pay by the positive quotient
bound. Only precisions v<V require inspection. More generally a
known least exponent at precision P determines every smaller one by
reduction modulo M_v, replacing residue0 by M_v. At a current v,
if a_v>=v, every precision v' from v through a_v is nonpaying;
the next possible precision is a_v+1. If a_v>=P, no further
precision below P needs inspection.

No chosen numerical precision is assumed sufficient: if it does not
reach a closing condition, the result is incomplete. The theorem
gives a finite decision criterion even without a fast closure, since
only v<N can pay. It gives no small bound uniform in y or n.

The evidence compares the least-lift calculation with literal inverse
enumeration on 6,320 ordinary pairs, retaining all 242 affordable
(v,least-s) pairs. Further exact certificates apply it to the stated
fixed original and are carried by the separate exclusion claim.

Integrality matters: a positive integer quotient in (1) is at least 1.
A3-adic or rational quotient does not give that bound. The formula
uses the 3x+1 fixed point -1. For 3x-1 the shifted coordinate is x-1
and the guard has the opposite sign. For 5x+1 the contraction factor
is 2/5 and the necessary bound s<v is false:7 --O E-->9 pays
original8 at intermediate9 with s=v=1. The criterion therefore
does not transfer as a false control-map termination argument.
