---
name: theory/models_computation/sparse_transport/L5156_excursion_head_family
title: "L5156: unbounded excursion heads with coupled valuations"
desc: "A countable literal head family contracts canonical height, has an injective incoming formula, and occurs on positive exponent classes at every depth."
tags: []
sources: []
id: L5156
statement: "Use the burst quotient of L5150 and H(j,v)=2^j v-1. For x=(j,v) in D, put t=2^j v, d=v3(t-2), u=(t-2)/3^d and s=v3(2+4^d u). If s>=d>=1, then P(x)=(s+1,(1+2^(2d-1)u)/3^s) lies in D, Q^d P(x)=x, and H(Px)+1<(8/9)^d t. The vector k_x=-sum_(i<d)L^i delta_Px satisfies delta_x-delta_Px=(I-L)k_x and ||k_x||_1=d. This domain at depth d is exactly t=2-2*3^d*4^(-d) mod 3^(2d). P is injective: for p=(h,w) in D, form N=3^(h-1)w-1 and e=v2(N); a preimage exists exactly when e=2d is positive even, d<=h-1, and u=N/2^(2d-1), t=2+3^d u recover a core state x=(v2(t),t/2^v2(t)); this x is the preimage. For every d>=1 and s>=d there are infinitely many odd r with x=(r,1) in this domain and those exact valuations d,s."
status: proved
tier: 0
lean: Collatz.L5156.claim
depends_on: [L5150]
created: 2026-10-26T16:40:00Z
updated: 2026-11-23T16:45:28Z
---

# L5156: unbounded excursion heads with coupled valuations

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5156_excursion_head_family/_proof|_proof]]: Literal inverse OE excursions, full incoming reconstruction and elementary ternary lifting.

***

**Dependency role.**
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]]
supplies the finite burst fibers and quotient used in the [proof](_proof.md).
The heads O^(d+1) E (OE)^(d-1) have unbounded length 3d, and every
additional output valuation is retained.

The proof is author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L5156.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide);
its proof uses the burst quotient and the burst-address lemmas of L5150. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays author-recorded (tier 0).
Its infinitely many admissible integer classes do not imply coverage of
every core state.

## Roadmap

The family, incoming reconstruction and positive sparse classes are proved.
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/head_grammar|grammar's complementary branch]]
has an explicit infinite failure family. Global production and the residual
occupation estimate remain open.

[[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_index|L5162]]
extends the literal formula to s<d and pays a larger contracting
subfamily with an explicit eighth-power record guard. The s>=d
statement here and its original charge convention remain as stated.

## Verification

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The evidence checks 84 coupled valuation examples, twenty modular exponent
lifts, six literal sparse representatives, and the complementary s=0 family.
