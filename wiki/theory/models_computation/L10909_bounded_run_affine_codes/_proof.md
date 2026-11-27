---
name: theory/models_computation/L10909_bounded_run_affine_codes/_proof
title: "Affine block codes on the bounded-run shift \u2014 proof"
desc: "Every rational affine source map on the full no-000/no-111 shift is a constant, a shift, or a consecutive triple sum, up to complement."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Affine block codes on the bounded-run shift — proof

***

Let sigma=q/p. The convergent 2-adic source series is
Phi(e)=-(R/p)sum_(j>=0)e_j sigma^j. Iterating the assumed coboundary
identity gives Phi(f(e))=c Phi(e)+h(initial state).
Compare legal sequences differing by one 0-to-1 flip far beyond that
state. Only m output positions change, so cancellation gives

```text
c=sum_(i=0)^(m-1) D_i lambda^i, D_i in {-1,0,1}.
```

This representation is unique: a difference has coefficients between
-2 and 2, and the rational-root theorem would make q divide its nonzero
leading coefficient if it vanished at p/q. Thus every legal flip of
coordinate i in a block changes f by the same D_i.

The graph of legal finite words under single-bit flips is connected.
Induct on length. Possible leading bits above a fixed legal tail form a
nonempty connected fiber. Adjacent tails have intersecting possible-bit
sets: disjoint singleton sets would require their first two bits to
change from 00 to 11 in a single flip. Lift a path through these
intersections. Any legal pair differing in one bit admits common legal
past and future, so the preceding comparison covers all these edges.
It follows that f(w)=A+sum D_i w_i on every legal block.

At any two positions separated by at least three, one may hold all
other bits fixed and realize all four choices without a forbidden
triple: choose opposite neighbors for each free bit and join them by
alternating stretches. Binary range of width one therefore forces
at most one of those two coefficients to be nonzero. The support has
span at most two. If exactly two coefficients are nonzero, their
projection realizes all four pairs and again has width at least two.
Three nonzero coefficients must be consecutive with equal signs;
mixed signs have width three on the six legal triples. A single
coefficient is +/-1. This gives precisely the listed rules.

For existence, the projection to coordinate i sends y to y_i and has
coefficient lambda^i with rational finite-state correction obtained by
iterating qy'=py+R e. Complement sends y to -y-1. The triple rule sends
y to y_i+y_(i+1)+y_(i+2)+1, giving coefficient
lambda^i(1+lambda+lambda^2). Constants have c=0,h=-f.
Any difference between two choices of h grows by lambda along every
infinite path in a finite state graph, and is bounded; it is therefore
zero. No positive coefficient is smaller than one.

Exact coboundary systems for all 66,644 binary rules at memories
1 through 5 give 4,6,10,14,18 solutions, respectively. These finite
checks supplement, rather than establish, the all-memory argument.
