---
name: theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate
title: "L11414: Native positive conic certificates"
desc: "A nonnegative conic lift proves nonvanishing at the unchanged original and retains primitive cancellation and the actual terminal mass."
tags: []
sources: []
id: L11414
statement: |
  Let p>q>=2 be coprime, d=p-q, h,K>=1, and suppose
  qZ_(i+1)=pZ_i+d e_i holds in positive integers through N=h+K
  binary digits. Set M_ij=p e_(i+j)-q e_(i+j+1) for i<h,j<K.
  If C>0 and b_j>=0 are integers with Mb=C(e_0,...,e_(h-1)),
  put c_raw(x)=C+(qx-p)sum_(j<K)b_j x^j, g=gcd(coefficients(c_raw)),
  c=c_raw/g, a_i=sum_(j<K)b_j e_(i+j), and beta=q/p. Then
  R_i(c)=0 for i<h, c(p/q)=C/g,
  g S_0(c)=C Z_0+d a_0>0, and q^h divides S_0(c).
  If gcd(C,b_0,...,b_(K-1))=1, then gcd(C,g)=1 and g|q^K.
  Moreover, with xi_h=beta^h Z_h<=Z_0+1,
  S_0(c)=(C/g)xi_h+(d/g)beta^h a_h. Consequently
  1 <= (Z_0+1)C/(g q^h)
       + min(delta(c_raw),d a_h)/(g p^h).
  Every quantity uses the same original and the full endpoint N.
status: proved
tier: 0
lean: Collatz.L11414.claim
depends_on: ["L11408"]
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# L11414: Native positive conic certificates

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_proof|_proof]]: A nonnegative conic lift proves nonvanishing at the unchanged original and retains primitive cancellation and the actual terminal mass.

***

This author-recorded finite certificate uses [[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|the full endpoint slab]]. Its two positive price terms remain arithmetic obligations; neither is an asymptotic upper bound.

The declaration named in the `lean:` field, `Collatz.L11414.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). The Lean proof uses the slab part of L11408. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
