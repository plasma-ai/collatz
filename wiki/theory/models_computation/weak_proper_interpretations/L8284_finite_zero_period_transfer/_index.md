---
name: theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer
desc: "Nilpotent zero maps defeat length-plus-state values; F^5=F with an odd translation defeats every proper length-and-state readout."
tags: []
sources: []
id: L8284
statement: |
  For actual binary states with z(2m)=Fz(m)+c, if F^d=0
  for some d>=1, no finite readout W(n)=floor(log_2 n)+R(z(n))
  is weak on every shortcut Collatz edge, regardless of the odd map.
  If instead F^5=F and z(2m+1)=z(m)+v, then no readout
  W(n)=R(floor(log_2 n),z(n)) finite on reached pairs, uniformly
  proper in length, and weak on every such edge exists. This includes
  F^2=F and F^3=F, in every finite dimension and for every s,c,v.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_proof|_proof]]: Nilpotent reset endpoints and exact finite-period equality transfers.

[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/evidence/_index|evidence/]]: Solver-free exact replay with finite coverage and explicit mathematical limits.

***

The [proof](_proof.md) gives two mechanisms. Nilpotence resets both
endpoints of a finite expanding segment. For F^5=F, a four-phase digit
statistic identifies the endpoint of a native three-step segment with the
next member of a length-growing family. Repeated equality transfer bounds
their values, contradicting properness.

Equality steps change the represented integer; the resulting infinite
transfer closure is not a native divergent orbit. The induction is supplied
directly. Author-recorded, tier 0. The [evidence](evidence/_index.md) replays
the fixed period-four pump, each residue class and universal state formulas.
The period-three case with an arbitrary nonquadratic readout stays open.

## Roadmap

The stated nilpotent and $F^5 = F$ transfer obstructions are closed at author standing (tier 0; no independent review or Lean formalization). Resolving the period-three case with an arbitrary nonquadratic readout remains open.
