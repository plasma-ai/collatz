---
name: theory/models_computation/pair_trace/L10420_negative_marked_coefficients
desc: "Negative marked coefficients have a uniform exponentially discounted binomial-tail bound."
tags: []
sources: []
id: L10420
statement: |
  For n>=1, 0<=h<=n, 0<=k<n define
  eta_{n,k}(h)=binom(h,k)(2h-n-k)/[(n-k)binom(n,k)2^{n-k}],
  with binom(h,k)=0 for k>h. For 0<p<1 let
  tau_{n,k}(p)=Pr(Bin(n,p)>k) and
  W_{n,h}(p)=sum_{k<n}tau_{n,k}(p)(-eta_{n,k}(h))_+.
  Then W_{n,h}(p)<=[np/(1-p)]2^{-n}
  [p+sqrt(p^2+(1-p)^2)]^n.
  For rho=487/500 and gamma=99/100,
  rho^n W_{n,h}(1/7)<=n gamma^n/(6*2^n).
status: proved
tier: 0
lean: Collatz.L10420.claim
depends_on: []
created: 2026-10-28T12:30:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/pair_trace/L10420_negative_marked_coefficients

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10420_negative_marked_coefficients/_proof|_proof]]: A binomial-tail calculation bounds every negative marked word coefficient.

***

This is a finite combinatorial theorem. Its application pays rightward carry shifts; it does not control positive branch imbalance by itself.

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. The declaration named in the `lean:` field, `Collatz.L10420.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); no `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.
