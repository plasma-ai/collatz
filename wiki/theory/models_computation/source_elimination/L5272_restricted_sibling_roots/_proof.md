---
name: theory/models_computation/source_elimination/L5272_restricted_sibling_roots/_proof
title: "Proof: root obstructions to restricted sibling constructors"
desc: "Two exact incoming-root classifications rule out universal rank descent by greedy and canonical-sibling moves outside any finite base."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: root obstructions to restricted sibling constructors

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

Throughout, T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
For positive odd n put rho(n)=kappa(n+1), where
kappa(a)=2^v3(a)*a/3^v3(a); for even n first take its odd part.
Canonical ranks are the positive even integers prime to3; their canonical
heads are R-1. The exact positive fiber convention is supplied by
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive integer fibers]].

For any positive a define kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive
even integers prime to 3. A rank R=2^i*w in S has odd representatives

    h_j=2^(i-j)*3^j*w-1,  0<=j<i,  gcd(w,6)=1.

The canonical head is h_0=R-1. Every h_j lies on its initial forward
odd run. The literal sibling V(h)=4h+1 satisfies T^3(V(h))=T(h), with
the word OEE from V(h). This identity is specific to 3x+1.

Define the deterministic constructor

    A(R)=4R-2                         (R=1 mod3),
    B(R)=kappa(2R-1)                  (R=2 mod3),
    Phi(R)=A(R) or B(R), respectively.

B is one inverse E followed by the complete inverse O tail. A is the
canonical sibling. It gives the exact calibration:

    112 -> 446 -> 176 -> 104.

It nevertheless cannot give rank descent outside any finite base. Write
an output Q=2^i*w. Its possible B predecessor is (3^i*w+1)/2, legal
exactly when 3^i*w=3 mod4. Its possible A predecessor is (Q+2)/4, legal
exactly when Q=14 mod24. These images are disjoint: at i=1 the B image
is 2 mod8 and the A image is 6 mod8. Thus Phi is injective. Its roots are

    i=1, w=11 mod12; or i>=2, 3^i*w=1 mod4.

Every 48j+4 is a root. Distinct roots have disjoint infinite forward rays,
each with an attained integer minimum. These minima are distinct and
unbounded; starting at one never gives a smaller rank. This is a proof
against the specified supplier, not a finite-search failure.

The enlarged graph adds the canonical sibling everywhere:

    Sigma(R)=kappa(4R-2)=A(R) or 2B(R).

Its extra predecessors fill precisely the roots with i>=2. The graph
with Phi and Sigma still has indegree at most one, and all Q=22 mod24
remain roots. Their forward reachable sets are disjoint, so their attained
minima again disprove universal descent, even with adaptive choices of
the two moves and any finite verified base.
