---
name: theory/models_computation/L9534_mechanical_gap_floor_inheritance
desc: "A hard factor transfers its positive gap floor to any containing critical factor with an explicit signed-error loss."
tags: []
sources: []
id: L9534
statement: |
  Put alpha=log2(3)-1. Let mu(w) be the least positive integer surviving
  G_A(d)=2d/3 with guard 3|d and G_B(d)=floor((4d+1)/3). If a critical
  mechanical factor v contains w at position j (zero based), then
  mu(v)>(mu(w)-j/2)/2. If every N consecutive starts hit w, |w|=k,
  then phi(N+k-1)>(mu(w)-(N-1)/2)/2, where phi(m) is the least mu
  over all length-m critical factors, including both boundary codings.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9534_mechanical_gap_floor_inheritance

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9534_mechanical_gap_floor_inheritance/_proof|_proof]]: Author-recorded proof of L9534, including its hypotheses, exact scope and limitations.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9534_mechanical_gap_floor_inheritance/_proof|proof]] gives the
complete argument and its scope. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

This proves inheritance with all guards and errors. It provides the arithmetic transfer used by [[theory/models_computation/L9535_priced_hard_factor_transfer/_index|L9535]]; it does not construct a hard factor.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
