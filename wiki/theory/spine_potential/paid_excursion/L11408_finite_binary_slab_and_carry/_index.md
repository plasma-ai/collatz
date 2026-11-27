---
name: theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry
title: "L11408: Finite binary slab and exact carry depth"
desc: "One positive original pays both the real slab and the full integer endpoint; deeper failed carries certify nonvanishing."
tags: []
sources: []
id: L11408
statement: |
  Let p>q>=2 be coprime integers, d=p-q, rho=p/q, beta=q/p.
  Suppose qZ_(i+1)=pZ_i+d e_i holds in positive integers through
  N=h+J-1 digits, with h,J>=1 and e_i in {0,1}. For c in Z^J put
  R_i=sum_j c_j e_(i+j), S_i=sum_j c_j Z_(i+j),
  phi=sum_j c_j rho^j and delta=max(sum_(c_j>0)c_j,-sum_(c_j<0)c_j).
  If R_i=0 for i<h, then q^h divides S_0 and
  |S_0-xi phi|<=delta beta^h, where xi=Z_0+(d/p)sum_(i>=0)e_i beta^i
  uses any binary extension of the admitted word and lies in [Z_0,Z_0+1].
  If q=2^a, define u_0=0 and u_(k+1)=(p u_k+d R_(h+k))/q
  while integral. If the first failure is at k, with
  b=nu_2(pu_k+dR_(h+k))<a, and digit h+k+J-1 is admitted,
  then S_0!=0 and nu_2(S_0)=a(h+k)+b.
status: proved
tier: 0
lean: Collatz.L11408.claim
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# L11408: Finite binary slab and exact carry depth

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_proof|_proof]]: One positive original pays both the real slab and the full integer endpoint; deeper failed carries certify nonvanishing.

***

This is an author-recorded finite consumer, tier 0. The upper construction needed to use it asymptotically remains open.

The declaration named in the `lean:` field, `Collatz.L11408.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
