---
name: theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_proof
title: "Proof of the cyclic common-multiplier lattice criterion"
desc: "Full cyclic closure forces a smooth lattice; the incoming and outgoing rows at a maximum force a sharp intercept range."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of the cyclic common-multiplier lattice criterion

***

Use the notation of the claim and put D=Q-P>0. Write the itinerary length
as h and its selected intercept at step i as N_(j_i).

## Real bounds from closing

Each map is

    u -> (P/Q)u + (1-P/Q)(N_j/D).

The multiplier P/Q lies strictly between zero and one. Composing h such
maps and solving its fixed-point equation expresses the starting coordinate
as a convex combination of their centers N_(j_i)/D. The same calculation
after each cyclic rotation shows that

    N_0/D <= u_i <= (N_0+SC)/D

at every boundary. This step applies to real cycles as well as integer
ones; integrality has not yet been used.

## The lattice is forced by the entire cycle

Set Z_i=D*u_i-N_0, an integer. Every row becomes

    Q Z_(i+1) = P Z_i + D S c_(j_i).

Composing all h rows, with the closing row included, shows

    S divides (Q^h-P^h) Z_i.

The integer Q^h-P^h is odd and is nonzero modulo three. Every prime factor
of S is two or three, so it is coprime to S. Consequently S divides Z_i
for every i. This conclusion would not follow from an arbitrary finite
prefix, or from independently selected residues for different phases.

Put z_i=Z_i/S. The real bounds and ordinary integrality now give

    z_i is an integer in [0,C],
    Q z_(i+1) = P z_i + D c_(j_i).

Reduce the second equality modulo Q. Since D=Q-P and P is invertible
modulo Q, it gives z_i=c_(j_i) modulo Q. Thus for an integer k_i,

    c_(j_i)=z_i+Q k_i,
    z_(i+1)=z_i+D k_i.

Since both z_i and c_(j_i) lie in [0,C] and C<P+Q<2Q, every k_i
belongs to {-1,0,1}. Suppose the cyclic coordinates are not constant and
let z_max be their maximum. A maximal consecutive plateau at this value
is entered from below and exited to below. The entering row has k=1,
source z_max-D, and intercept

    c_in=z_max-D+Q=z_max+P.

The exiting row has k=-1 and intercept c_out=z_max-Q. Both intercepts
belong to [0,C]. Hence z_max>=Q and C>=z_max+P>=P+Q, contrary to the
hypothesis. The normalized coordinates are therefore constant. Their row
then forces c_(j_i)=z_i for every i, so the selected intercepts and the
original coordinates are also constant. This proves the claim.

## Scope controls

The maps (3u+1)/4 and (3u+8)/4 have the ordinary mixed cycle
4 -> 5 -> 4, using the second map and then the first. Here S=1 and C=7,
so C=P+Q. The strict range threshold is sharp for the stated general
affine-family theorem.

For the maps (3u+1)/4 and (3u+2)/4, the criterion holds, while u=1 is a
fixed point of the first map. Replacing the intercepts by -2 and -1 also
preserves constant integer fixed points. Thus the theorem does not discard
the constant or signed controls by an implicit positivity assumption.

This is a criterion for a specified affine family. It neither assigns
every literal cycle to that family nor asserts a general exclusion for a
sign-changed or multiplier-changed Collatz map. Those maps' known cycles
remain outside any conclusion unless all stated hypotheses and the chosen
block representation have separately been checked.
