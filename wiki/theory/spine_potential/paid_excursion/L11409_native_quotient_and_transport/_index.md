---
name: theory/spine_potential/paid_excursion/L11409_native_quotient_and_transport
title: "L11409: Integral native quotient and adjacent transport"
desc: "Removing zero-evaluation coboundaries gives two integral coordinates; source shear and adjacent correction retain the unpaid lift norm."
tags: []
sources: []
id: L11409
statement: |
  In the setting of L11408 set A_(h,J)=(e_(i+j))_(i<h,j<J),
  L_h=ker_Z A_(h,J), E(c)=q^(J-1)phi(c), Y_h(c)=S_0(c)/q^h.
  The kernel T_h of (E,Y_h) on L_h equals
  (qx-p)ker_Z A_(h+1,J-1). If J>=h+2 and H_(h+1) is nonsingular,
  L_h/T_h is a free rank-two lattice with image U_h in Z^2.
  Changing v_0 to v_0+k q^(h+J-1) in Z=(p-q)v+r shears this
  image by (E,Y)->(E,Y+(p-q)k E).
  For fixed J, additionally assume admission through h+J digits,
  that U_h and U_(h+1) have rank two, and that
  gp=gcd R_(h+1)(ker_Z A_(h+1,J-1))>0. With
  g0=gcd R_h(L_h), det(U_(h+1))g0=det(U_h)gp.
  A Bezout vector P with R_(h+1)(P)=gp gives t=(qx-p)P;
  C=qgp/gcd(qgp,R_h(c)), a=C R_h(c)/(qgp), c'=Cc-at
  satisfies c' in L_(h+1), (phi,S_0)(c')=C(phi,S_0)(c),
  and delta(c')<=C delta(c)+|a|delta(t).
status: proved
tier: 0
depends_on: ["L11408"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:46:16Z
---

# L11409: Integral native quotient and adjacent transport

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11409_native_quotient_and_transport/_proof|_proof]]: Removing zero-evaluation coboundaries gives two integral coordinates; source shear and adjacent correction retain the unpaid lift norm.

***

The finite quotient and transport identities are author-recorded, tier 0. They use [[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|the complete admitted slab]]; no upper bound on the norms of the integral lifts follows.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
