---
name: theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_proof
title: "Proof: the complete fiber parent and its first-return conjugacy"
desc: "All fiber siblings fill the missing roots and yield an explicit unique parent conjugate to first return to integers congruent to two modulo six."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: the complete fiber parent and its first-return conjugacy

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

Throughout, T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
For positive odd n put rho(n)=kappa(n+1), where
kappa(a)=2^v3(a)*a/3^v3(a); for even n first take its odd part.
Canonical ranks are the positive even integers prime to3; their canonical
heads are R-1. The exact positive fiber convention is supplied by
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers]].

Let S denote the canonical rank set. Use B(R)=kappa(2R-1) for R=2 mod3
and V(h)=4h+1.
For R=2^i*w in S, its odd fiber is
h_j=2^(i-j)*3^j*w-1, 0<=j<i, with w odd and prime to3.
Each such head lies on the initial odd run of R-1.
[[theory/models_computation/source_elimination/L5272_restricted_sibling_roots/_index|L5272 classifies the roots before adding all fiber siblings]].

The missing information is the other heads in the same odd fiber. Include
the sibling of EVERY h_j. For j>=1 its output rank is already canonical:

    Q_j=2^(i-j+2)*3^j*w-2 =22 mod24.                         (15)

Conversely, for every Q=22 mod24 factor

    Q+2=2^(a+2)*3^j*w,  a>=1, j>=1, gcd(w,6)=1.

There is exactly one parent R=2^(a+j)*w and one fiber index j<i=a+j.
This parent is smaller than Q. For example, rank4 has heads3 and5;
the sibling of5 is21, whose rank22 was missing from both restricted
graphs. The full-fiber extension fills every root, without creating
multiple parents.

The full graph consists of B edges where R=2 mod3 and sibling edges
from all heads in each fiber. Every Q in S has exactly one incoming
edge, so define its parent P(Q). With Q=2^i*w it is

    P(Q)=(3^i*w+1)/2             if 3^i*w=3 mod4;
    P(Q)=(3^(i-1)*w+1)/2         if 3^i*w=1 mod4 and i>=2;
    P(Q)=kappa((Q+2)/4)          if i=1 and w=3 mod4.         (16)

The first case reverses B and has even cost c(Q)=1. The other two
reverse sibling edges and have cost c(Q)=2. In particular P(2)=2
has cost1, and P(4)=2 has cost2. These are literal coalescence costs,
not even stopping times before first hitting1; that latter clock has
an extra terminal exception at4 and is not used here.

The parent has an unconditional first-return identification. Put

    Psi(Q)=3^i*w-1,     M={positive y: y=2 mod6}.

Psi is a bijection S->M: its inverse is kappa(y+1). This inverse is
NOT the ordinary rank rho(y), which would first take the odd part.
Psi(Q) is the first even endpoint of the canonical head Q-1.

Let J be the first positive-time return of T to M. It is defined for
every y in M without any termination assumption. If v2(y)=1, take
one even step and then the complete odd run. If v2(y)>=2, take two
even steps, followed by an odd run if the result is odd. The first
intermediate even value in the latter case is 1 mod3 and hence outside
M. Every odd shortcut has output 2 mod3, and an all-odd run is finite:
its shifted numerator loses a factor of two at each step. Thus these
are exactly the first returns, with even cost1 or2 respectively.

The identity is

    J(Psi(Q))=Psi(P(Q)).                                    (17)

For the first case of (16), y/2=P(Q)-1, so the following odd run ends
at Psi(P(Q)). For the second put p=P(Q); then y/4=T(p-1).
For the third put a=(Q+2)/4 and p=kappa(a). The head a-1 is in p's
odd fiber, and y/4=T(a-1). In both sibling cases the remaining odd
run therefore ends at Psi(p), possibly with no further odd step.
This proves (17), including the absorbing component, with no appeal
to finite stopping time.

Every positive T orbit reaches M after a finite initial segment: divide
to an odd integer if necessary, then finish its finite odd run. The
base has Psi(2)=2 and J(2)=2. Consequently

    every P orbit reaches2  <=>  every positive T orbit reaches1. (18)

The surviving repair is therefore a first-return conjugacy, not a
strictly weaker obligation. It explains exactly why all roots disappear.
Positive even costs alone are not a well-founded measure; using a finite
remaining stopping clock would assume the conclusion.

One additional clock identity is useful for literal comparisons. For odd
n let a=v2(3n+1) and U(n)=(3n+1)/2^a. Then

    P^floor(a/2)(rho(n))=rho(U(n)).                          (19)

To prove it, enumerate the odd predecessors of m=U(n). Their least
legal exponent is a0=1 when m=2 mod3 and a0=2 when m=1 mod3; m is
never divisible by3. The a0=1 predecessor shares m's fiber. The a0=2
predecessor has rank B(rho(m)); here m is canonical. Raising the
exponent by2 applies V once. Full-fiber sibling edges therefore give
exactly (a-a0)/2 additional parent steps. This proves (19), with the
self-edge at2 retained where needed. The corresponding actual even
count is a-1, between floor(a/2) and twice that number.
