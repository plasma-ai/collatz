---
name: theory/models_computation/sparse_transport/L8073_relative_window_lifts/_proof
title: "Relative window bases give all-target monic certificates — proof"
desc: "Proof of relative window bases give all-target monic certificates."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:01:35Z
---

# Relative window bases give all-target monic certificates — proof

Because G is a row basis of Gamma, each t in Gamma has a unique integral
coordinate row z with t=zG. Restricting to the pivot columns gives
z=t_J G_J^(-1), so r=zRmat=t_J C is integral and rV=t. Maximizing each
linear coordinate of t_J C over the binary cube gives exactly the stated
K. It is an all-target bound, not a sample of targets. Equality outside
the pivot coordinates uses membership in Gamma. For rank zero the only
target is zero and needs no coefficients.

On the actual positive path, Y_m<=q^(D-m)Y_D for m<D. Thus

    |sum_(m<N) r_m Y_m|
      <=K Y_D q^g(1-q^N)/(1-q)<Y_D.

The monic form Z is positive and less than 2Y_D. Its window relation
gives B^w|Z by L8072. The native source inequality strengthens the
contradiction test to B^(w+D)>14M A^D R.

A finite certificate consists of G,Rmat, the pivot columns, equality
G=Rmat V, and equality of the two integer row lattices. HNF can verify
the last condition. Reducing [I_N | S V] can find cheaper certificates,
but an LLL output or a poor HNF lift is not a uniform height theorem.

The full-rank cyclic matrix J-I has index w-1 and never becomes
primitive by repeating its windows. It shows why membership must not
be omitted. The field family L8074 shows why a large index does not
by itself force large relative coefficients.
