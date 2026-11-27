---
name: theory/spine_potential/paid_excursion/L11404_native_small_relation_propagation
title: "L11404: Native small-relation propagation"
desc: "A positive infinite binary source has no zero state relation with both coefficient-sign sums below its denominator."
tags: []
sources: []
id: L11404
statement: |
  Let p>q>=2 be coprime integers, d=p-q and rho=p/q. Suppose
   qZ_(n+1)=pZ_n+d e_n holds for all n>=0 in positive integers,
   with e_n in {0,1}. For a finite integer vector c define
   delta(c)=max(sum_(c_j>0)c_j,-sum_(c_j<0)c_j).
   If sum_j c_j Z_j=0 and delta(c)<q, then c=0.
   Consequently, if q^3>p^2 and
   M log(q^3/p^2)>=log(2(q-1)(Z_0+1)/rho), every nonzero
   c in ker_Z(e_(i+j))_(i<M,j<2M) satisfies delta(c)>=q.
status: proved
tier: 0
depends_on: [L11401]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# L11404: Native small-relation propagation

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11404_native_small_relation_propagation/_proof|_proof]]: A positive infinite binary source has no zero state relation with both coefficient-sign sums below its denominator.

***

This is an author-recorded infinite-source restriction, tier 0.
 The [proof](_proof.md) propagates a zero relation using the binary
 digit range and then excludes an eventually periodic positive tape.
 **Dependency role.** [[theory/spine_potential/paid_excursion/L11401_native_hankel_kernel_price/_index|L11401 forces zero evaluation from the displayed unchanged-source threshold]].
 The restriction is necessary, but the uniform upper supplier restricted
 by it is refuted by L11403.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

The statement is settled at author scope; the source-dependent upper price remains open.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
