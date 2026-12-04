---
name: theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound
desc: |
  All primitive nonbase proportional Pell factor equalities have an explicit uniform finite parameter ceiling.
tags: []
sources: []
id: L10643
statement: |
  Let g>1 be odd and prime to 3, let r,s be coprime positive odd integers,
  let a>=1, c=2^a and 3 divide cg^r-1. Define U_-1=0, U_0=1,
  U_(h+1)(z)=2zU_h(z)-U_(h-1)(z), W_(2h+1)=U_h+U_(h-1),
  V_(2h+1)=U_h-U_(h-1). If positive odd j,J prime to 3 satisfy
  g^s W_j(6g^s+1)^2=g^r V_J(2cg^r-1)^2, then either
  r=s=j=J=1, or log(g)<2000, a<10^90, r+s<10^90 and
  max(j,J)<10^291. This bounds a finite set without excluding it
  or asserting that a positive ordinary cycle produces such a junction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:34:19Z
---

# theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_proof|_proof]]: All primitive nonbase proportional Pell factor equalities have an explicit uniform finite parameter ceiling.

***

**Standing.** Author-recorded, tier 0; no independent review is claimed.
The [complete derivation](_proof.md) uses
[[../library/matveev_2000_linear_forms/_index|Matveev's additive Corollary 2.3]]
three times, with explicitly different logarithmic forms. The integer
prime-to-3 core makes the rational form nonzero; retained-prime laws and
primitive normalization control both core exponents.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|exact supporting checks]]
verify the displayed integer constants and local witnesses. Finite tests do
not certify the unbounded analytic proof. The remaining finite region is
far too large for the present exhaustive computation.

This addresses the parameter-bound link of
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|integral junction separation]].
Uniform emptiness and actual cyclic extraction remain separate obligations.

## Roadmap

The displayed bound is proved at author standing; nothing in it is open. Emptying the bounded finite region and actual cyclic extraction remain open in the linked junction-separation account.
