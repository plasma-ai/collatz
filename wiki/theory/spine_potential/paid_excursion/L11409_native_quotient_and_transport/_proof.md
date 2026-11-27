---
name: theory/spine_potential/paid_excursion/L11409_native_quotient_and_transport/_proof
title: "L11409: Proof"
desc: "Removing zero-evaluation coboundaries gives two integral coordinates; source shear and adjacent correction retain the unpaid lift norm."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11409: Proof

***

Use the definitions and endpoint divisibility of
[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|L11408]].
For an integer polynomial P, with D(x)=qx-p, direct calculation gives

    S_i(DP)=d R_i(P),   R_i(DP)=qR_(i+1)(P)-pR_i(P).

If E(c)=0, the primitive polynomial D divides c in Z[x]: rational
division followed by Gauss's lemma is integral. If also S_0(c)=0,
then R_0(P)=0. The h equations R_i(c)=0 propagate this zero through
R_h(P). The converse is immediate, proving the exact integral kernel
identity. Nonsingularity of H_(h+1) gives ranks h and h+1 for the
two Hankel matrices, hence ranks J-h and J-h-2 for L_h and T_h.
Its quotient is the image of an integer map in Z^2 and is torsion-free.

If the original is changed by kq^N, N=h+J-1, the admitted word stays
unchanged and each Z_j changes by d k q^N rho^j. Consequently Y
changes by d k E. The image index does not change. In slab coordinates

    |Y-alpha E|<=delta/p^h,    alpha=xi/q^N,

alpha changes by d k too. Thus the index does not price an integral
preimage at the unchanged original; the latter still needs Y!=0 and
|alpha E|+delta/p^h<1 for a contradiction.

For adjacent h, the image of R_h on T_h is qgp Z. A class modulo
T_h has a representative in L_(h+1) exactly when its R_h value is
divisible by qgp. Since R_h(L_h)=g0 Z and g0 divides qgp, the index
of the embedded next image (E,Y_(h+1))->(E,qY_(h+1)) is qgp/g0.
Taking determinants yields

    q det(U_(h+1))=(qgp/g0)det(U_h).

An integral Bezout combination exists by the definition of gp using a
complete integer kernel. The stated t kills E and S_0 and has
R_h(t)=qgp. Hence c'=Cc-at kills the extra row without losing any
earlier row. Homogeneity and the triangle inequality for delta give
the claimed coordinate and price formulas. Admission through h+J
digits suffices for all quantities in this adjacent construction.

Neither the index identity nor scalar transport is an upper price.
Starting from c=1 preserves S_0/phi=Z_0; its real term already pays
the nonzero integer lower bound. Starting from x^jD with e_j=1
preserves phi=0 and S_0=d up to clearing; its tail term already pays.
Mixing directions is not excluded, but their actual integral lifts
must still be paid.
