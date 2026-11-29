---
name: theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions
desc: "Exact clock and odd-count charges classify resolved merger classes and exclude specified odd minus-one and negative fractional dyadic cuts."
tags: []
sources: []
id: L5261
statement: >-
  Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, q_t(x) count odd letters in the first t steps, and for each positive x reaching 1 let H(x)=tau(x)-2*kappa(x), with first hitting time tau and its odd count kappa. For resolved x,y and prescribed integers Delta,a, there are t,r>=0 with T^t(x)=T^r(y), t-r=Delta and q_t(x)-q_r(y)=a if and only if H(x)-H(y)=Delta-2a. For n=2^B C-5, B=3l+1, l>=1, C positive odd and 3|n, an actual incoming word of length r and k odd letters meeting at original time t has terminal affine shadow beta=p-2^e*3^a*C, where e=B+r-t and a=q_t(n)-k; its reduced denominator is exactly 2^max(0,-e)*3^max(0,-a). Final integrality of a fixed inverse word from a positive integer meeting forces all intermediate positive-integer parity guards. For t=B+h with h>=1, the exact dyadic h-cut means reversing h letters; write s for the exponent of three in its remaining source coefficient. An integer shadow -1 reached after that cut and j>=1 further inverse letters has odd head 2^j*3^(s-j)*C-1, 1<=j<=s, in the canonical fiber p_s=2^s*C-1 of rank 2^s*C. For resolved n and p_s its occurrence at some clock is equivalent to H(n)-H(p_s)=B-s. The strictly paying odd range is 1<=s<=3l. For (l,C)=(1,5) and (3,1175), none of these paying odd minus-one classes occurs at any clock, and no negative ternary-fractional exact h-cut (e=0,a<0,beta<0) occurs at any clock. Even h-cuts, other shadows and longer incoming words with e>0 are not excluded.
status: proved
tier: 0
lean: Collatz.L5261.claim
depends_on: [L5150]
created: 2026-10-26T22:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_proof|_proof]]: Exact clock and odd-count charges classify resolved merger classes and exclude specified odd minus-one and negative fractional dyadic cuts.

***

The [proof](_proof.md) is author-recorded, tier 0. It converts a restricted
all-clock inverse search into finite, individually resolved orbit data.
The exclusion concerns specified clock/count classes, not arbitrary smaller
ancestors or the forward termination of the source.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the positive odd fibers and their canonical rank]].
The clock cocycle and final-integrality lemma are derived directly here.

## Roadmap

The stated classification and two finite-input exclusions are proved at
author standing. Selecting an early merger for an arbitrary unresolved
source remains open in the [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|primitive selector argument]].
The even h-cut is separate from its later odd representatives.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py

The evidence resolves every orbit used in the finite exclusions, checks
partial-tail canonicalization, and tests the stated literal controls.
The all-clock conclusions use the written cocycle reduction, not an
extrapolation from a bounded inverse search.

## Standing

The declaration named in the `lean:` field, `Collatz.L5261.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its Lean proof uses L5150's burst
address. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the card stays
author-recorded (tier 0).
