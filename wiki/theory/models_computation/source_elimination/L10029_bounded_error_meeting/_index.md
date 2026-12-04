---
name: theory/models_computation/source_elimination/L10029_bounded_error_meeting
desc: "An unrestricted-clock meeting bound with explicit absolute base errors and canonical-clock transport."
tags: []
sources: []
id: "L10029"
statement: "Let X0,Z0 be positive integers following the native shortcut 3x+1 map to Xt=Zs, with odd counts o,b. Let positive bases P0,Pprime0 satisfy |X0-P0|,|Z0-Pprime0|<=K, K>=0, and transport each base by 3/2 on its own actual odd steps and 1/2 on its actual even steps. If delta=|ln(Pt/Pprime_s)|>0 and m is the minimum over both actual prefixes, then m<=K+(2K+max(o,b)/3)/delta. If eta=|ln(X0/P0)-ln(Z0/Pprime0)|<delta, then also m<=max(o,b)/(3(delta-eta)). Canonical normalization preserves an absolute base-error bound max(K,1), with canonical-head meeting clock a+s-q after q initial even steps and a=v3(oddpart(Z0)+1), provided s>=q."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10029_bounded_error_meeting

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10029_bounded_error_meeting/_proof|_proof]]: An unrestricted-clock meeting bound with explicit absolute base errors and canonical-clock transport.

***

Let X0,Z0 be positive integers following the native shortcut 3x+1 map to Xt=Zs, with odd counts o,b. Let positive bases P0,Pprime0 satisfy |X0-P0|,|Z0-Pprime0|<=K, K>=0, and transport each base by 3/2 on its own actual odd steps and 1/2 on its actual even steps. If delta=|ln(Pt/Pprime_s)|>0 and m is the minimum over both actual prefixes, then m<=K+(2K+max(o,b)/3)/delta. If eta=|ln(X0/P0)-ln(Z0/Pprime0)|<delta, then also m<=max(o,b)/(3(delta-eta)). Canonical normalization preserves an absolute base-error bound max(K,1), with canonical-head meeting clock a+s-q after q initial even steps and a=v3(oddpart(Z0)+1), provided s>=q.

The [proof](_proof.md) is author-recorded, tier 0. There is no independent
adversarial verification and no claim to a proof of the Collatz conjecture.

**Dependency roles.** The elementary inequality and normalization are proved directly. The optional power-of-2-and-3 corollary uses Rhin's published Proposition, whose proof is not verified here. The listed entrance formulas are examples, not premises of the inequality.

## How to verify

Read the elementary argument in the proof. Its optional logarithmic-measure corollary identifies the published input separately.

## Roadmap

The stated claim is proved at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/original_price_selection/_index|Pointwise original-priced selection]] remains open.
