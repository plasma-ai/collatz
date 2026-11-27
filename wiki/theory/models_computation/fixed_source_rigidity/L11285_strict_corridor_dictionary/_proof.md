---
name: theory/models_computation/fixed_source_rigidity/L11285_strict_corridor_dictionary/_proof
title: "L11285: proof"
desc: "Exact correspondence with a rational-power band, retaining positive integer sources and the boundary exception."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# L11285: proof

***

Put lambda=p/q, beta=q/p and c=p-q. For a positive integral binary
path define

    theta=y0+(c/p) sum_(j>=0)e_j beta^j,
    r_n=theta lambda^n-y_n=(c/p) sum_(j>=0)e_(n+j) beta^j.

An eventually zero tail would give q^k|y_N for every k, and an eventually
one tail gives q^k|y_N+1. Ordinary integrality and positivity exclude
both. Thus 0<r_n<1 and both symbols occur after every position.
The recurrence modulo q gives y_n=-e_n mod q, so h_n=(y_n+e_n)/q
is integral. Since r_n=(1-beta)e_n+beta r_(n+1), xi=theta/q satisfies

    xi lambda^n-h_n=(r_n-e_n)/q,
    |xi lambda^n-h_n|<beta/q=1/p.

Conversely, suppose xi>0 has all these strict nearest-integer distances.
Let h_n be the nearest integer, x_n=xi lambda^n-h_n and e_n=[x_n<0].
The integer k_n=p x_n-q x_(n+1)=q h_(n+1)-p h_n is zero when both
errors have the same sign, one when their signs are nonnegative then
negative, and minus one in the opposite case. Indeed the four open
intervals are (-q/p,1), (-1,q/p), (0,1+q/p), (-1-q/p,0), respectively.
They contain exactly the claimed integer. Thus k_n=e_(n+1)-e_n, and
y_n=q h_n-e_n satisfies q y_(n+1)=p y_n+c e_n.

These integer states tend to positive infinity. A permitted integer state
<=0 cannot later enter the positive half-line: 0 and -1 are fixed when
admissible, and at y<=-2 the next state is at most (p y+c)/q<-1.
Consequently y0>0. The first part now applies to this path. Since
y_n/lambda^n tends to q xi, it identifies theta=q xi and gives
y0=floor(q xi).

A boundary value h+/-1/p leaves the closed band in finitely many steps.
Its next value is (p h+/-1)/q. If nonintegral, its distance from Z is
at least 1/q>1/p. If integral and positive, repeated multiplication
by p/q eventually makes it nonintegral, since one nonzero integer
cannot be divisible by every q power. At that first step the same
distance bound applies. Therefore an orbit confined forever to the
closed band is confined to the open band as well.

Absence of positive ordinary binary paths is equivalent to: for every
xi>0 and every N>=0 there is n>=N with ||xi lambda^n||>1/p. A tail
confined to the band could otherwise be shifted to time zero. This
assertion implies the corresponding limsup lower bound; its converse
does not follow, because a strict-band sequence might approach its
boundary. No bare-limsup equivalence is claimed.

For the native chart y0=(p-q)u0+c0, retain floor(q xi)=c0 mod (p-q)
and u0>0. Universal all-y exclusion is stronger at the two larger
ratios. The signed points y=0,-1 are retained and do not correspond
to xi>0. The infinite positive 3/2 ceiling orbit satisfies the strict
band; this dictionary is not an exclusion theorem.
