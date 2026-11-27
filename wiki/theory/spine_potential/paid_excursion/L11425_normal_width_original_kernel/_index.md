---
name: theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel
title: "L11425: Normal widths for the original changing-core kernel"
desc: "The weighted original-source kernel has nonzero relations at every row height and at unbounded equal width; its exact primitive height remains unpaid."
tags: []
sources: []
id: L11425
statement: |
  Use X_n,O_n,b_n of L11424. For h>=1,K>=1 define
  A_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h,j<=K.
  Every nonzero integer c with Ac=0 has 16^h dividing S_0=sum c_j X_j and
  |S_0|<(K+1)||c||_infinity(m+1)(81/16)^K, with endpoint X_(h+K).
  If sigma(m)=infinity, every h admits some finite K and c with S_0!=0.
  Moreover there are unbounded h with det(Y_(i+j))_(0<=i,j<=h)!=0;
  at each such h, K=h gives rank A=h and a unique primitive kernel
  generator up to sign whose source value is nonzero. If v_j are the
  signed maximal minors of the primitive-row A and D=gcd(v_j), its
  minimum nonzero integer relation height is M_h=max|v_j|/D.
  The square augmented raw matrix C with first row (X_0,...,X_h)
  satisfies det C=16^h 3^(sum_(k=0)^(2h)O_k)det(Y_(i+j)).
status: proved
tier: 0
lean: Collatz.L11425.claim
depends_on: ["L11424"]
created: 2026-10-29T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# L11425: Normal widths for the original changing-core kernel

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel/_proof|_proof]]: The weighted original-source kernel has nonzero relations at every row height and at unbounded equal width; its exact primitive height remains unpaid.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_index|L11424 supplies nonrationality on a positive survivor]]. The finite transport uses every changing multiplier and the original endpoint. Normality supplies width and a nonzero direction, but not an upper primitive height. All mathematical results here remain author-recorded.

**Standing.** The [complete author proof](_proof.md) has no independent verification. The declaration named in the `lean:` field, `Collatz.L11425.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). Its proof imports the Lean modules of L11424 for the nonrationality of the normalized survivor series. It reads the statement for every positive `m` in the first and last clauses and under `sigma(m)=infinity` in the rest, and it proves the finite existence clause from the normal-index generator of the diagonal section. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

## Verification

The [[research/spine_potential/paid_excursion/weighted_kernels/evidence/_index|retained exact witnesses]] test the finite identities and controls. They do not prove an open asymptotic bound or confer an independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/weighted_kernels/_index|full argument and exact remaining height gap]] retain the fixed original and every endpoint.
