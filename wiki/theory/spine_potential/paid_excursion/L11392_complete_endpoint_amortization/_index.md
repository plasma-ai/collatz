---
name: theory/spine_potential/paid_excursion/L11392_complete_endpoint_amortization
title: "L11392: Complete endpoint amortization of admission counts"
desc: "An exact positive-source transport identity pays all periods and boundary terms, leaving a specific weighted discrepancy."
tags: []
sources: []
id: L11392
statement: |
  Use p,q,r,A_s from L11391 and A_0={0} modulo 1.
  For integers X>=0 let C_s(X) count positive w<=X with
  w modulo q^s in A_s. Put B_e=q^(-1)(r+e) modulo p and
  D_s(X)=#{1<=w<=X:w mod q^s in A_s,w mod p in {B_0,B_1}}
           -(2/p)C_s(X).
  Set X'=floor((pX+r)/q) and
  delta=1_(pX+r=q-1 mod q) 1_(X'+1 mod q^s in A_s)
         1_(X'+1=B_1 mod p).
  Then C_(s+1)(X)=(2/p)C_s(X')+D_s(X')+delta.
  For X_0=(q/2)^L, X_(j+1)=floor((pX_j+r)/q), define
  E_L=sum_(j<L)(2/p)^j D_(L-1-j)(X_(j+1)).
  Then C_L(X_0)=(2/p)^L X_L+E_L+B_L with
  0<=(2/p)^L X_L<=1+(r/(p-q))(2/q)^L and
  0<=B_L<=p/(p-2). An infinite positive original therefore
  forces liminf E_L/L>=log(q/2)/log(p/q).
status: proved
tier: 0
depends_on: [L11391]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:00:52Z
---

# L11392: Complete endpoint amortization of admission counts

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11392_complete_endpoint_amortization/_proof|_proof]]: Positive inverse sources, exact endpoint telescoping, and the loss in a generic absolute tail bound.

***

This author theorem consumes
[[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_index|L11391's exact admission and fixed-source count]].
The [proof](_proof.md) retains both inverse residues, full ordinary
periods and every endpoint contribution. E_L differs from the
unknown count by a bounded term. The identity alone supplies no
asymptotic upper estimate.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact evidence]]
checks 174 one-step transports and 15 complete telescopes, including
GE's offset 106, and exact CRT-period cancellation. There is no
independent examination or claimed incidence estimate.

## Roadmap

The identity and conditional lower consequence are proved at author
standing. A strictly subcritical liminf upper bound on E_L would
exclude the relevant native block language. It remains open at the
explicit expanding endpoints, and is not known to follow from the
conjecture. The elementary absolute tail estimate in the proof is
too costly to supply it.
