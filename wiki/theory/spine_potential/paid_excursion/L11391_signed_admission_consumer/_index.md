---
name: theory/spine_potential/paid_excursion/L11391_signed_admission_consumer
title: "L11391: A fixed positive source forces signed admission mass"
desc: "Exact binary admission sets, two Fourier recursions, and a source-paid lower bound for their Fejer mass."
tags: []
sources: []
id: L11391
statement: |
  Let p>q>=2 be coprime integers, q even, and let r be an
  integer with 0<=r<=q-2.
  For L>=1 put M=q^L, lambda_i=-q^i p^(-i-1) modulo M,
  b=r sum_(i<L)lambda_i modulo M, and
  A_L={b+sum_(i<L)e_i lambda_i modulo M:e_i in {0,1}}.
  A_L is exactly the set of L-step integral original residues
  for qv'=pv+r+e, and has 2^L distinct elements. Define
  H_L=2^(L-1), Y_L=(q/2)^L,
  K_H(t)=|sum_(j=0..H-1)exp(2 pi i j t)|^2/H^2,
  S_L=sum_(a in A_L)K_(H_L)(a/q^L).
  If one positive ordinary integer v_0 admits an infinite such
  recurrence, and B=v_0+(r+1)/(p-q), then, when Y_L>=B,
  S_L >= (4/pi^2)(log Y_L-log B)/log(p/q).
  In particular liminf S_L/L >=
  kappa(p,q)=4 log(q/2)/(pi^2 log(p/q)).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:00:52Z
---

# L11391: A fixed positive source forces signed admission mass

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_proof|_proof]]: Exact admission, amplification from one ordinary source, and signed recursions with their frequency loss.

***

The [proof](_proof.md) also gives the affine frequency recursion,
the two-lift recursion and the failure of a fixed collection of
shrinking frequency bands to close the former. All are author
arguments. No asymptotic upper bound is supplied.

The three native rows (9,8,0), (2187,2048,0), (243,128,106) have
positive kappa. Their
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|literal dictionaries]]
retain actual original and terminal admission. Excluding those
rows alone would still leave the general unchanged-source price open.

## Verification

[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|Executable evidence]]
retains six unchanged positive finite originals, all native parity
guards, exact residue identities, numerical Fourier first tests,
and the negative and full-binary controls. Floating sums supply no
proof of an asymptotic statement. No independent review is claimed.

## Roadmap

The consumer is proved at author standing. The optional sufficient
[[theory/spine_potential/paid_excursion/L11394_native_signed_upper_estimate/_index|subcritical upper estimate]]
is open; neither its necessity from the conjecture nor a bridge
from these three instances to the whole target is asserted.
