---
name: theory/models_computation/pair_trace/L6007_danger_height_separation
desc: "Finite stopped danger visits and bounded stopped logarithmic height separate the cycle and divergence obstructions."
tags: []
sources: []
id: L6007
statement: |
  For shortcut T and each dyadic N>=2 let I_N, h_N, tau_m, x_t
   be as in L6004. Count alive visits with m<=x_t(m)<2m and t>=h_N,
   separating odd and even inputs into O_N(H), E_N(H) for h_N<=t<H.
   Existence of a finite kappa_N with (O_N(H)-E_N(H))/2 <=
   kappa_N*(1+sqrt((O_N(H)+E_N(H))/4)) for all H>=h_N is equivalent
   to finitely many odd danger visits. This assertion for every N is
   equivalent to no nontrivial positive cycle. Boundedness in H of
   sum_(m in I_N,tau_m>H) log(x_H(m)/m), for every N, is equivalent
   to no divergent positive orbit. Their conjunction is equivalent
   to convergence of every positive integer to 1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6007_danger_height_separation

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6007_danger_height_separation/_proof|_proof]]: Proof of L6007: Finite stopped danger visits and bounded stopped logarithmic height separate the cycle and divergence obstructions.

***

The one-step danger observable is distinct from the horizon-dependent
branch advantage in L6004. Its square-root form does not control large
height excursions. Both global suppliers are open; their logical
separation does not establish either one.

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md).

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.
