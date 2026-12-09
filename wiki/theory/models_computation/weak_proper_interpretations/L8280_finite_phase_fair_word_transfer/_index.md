---
name: theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer
desc: "Finite floored additive lattice maps have finitely many asymptotic phases and uniform rates on sufficiently fair interval words."
tags: []
sources: []
id: L8280
statement: |
  Let G_0,G_1 be finite-dimensional maps whose rows are finite min/max
  expressions in coordinates plus finite real constants, with an outer zero
  floor, and let p be one fixed nonnegative initial state. Homogenize the
  floor by a fixed zero coordinate. There exist a nonempty finite set Pi of
  nonnegative rate vectors, closed under both recession maps, and an odd
  finite synchronizing word zeta. For every epsilon>0 there exist
  J,N0>=1 and rho,eta>0 such that every length-N word w, N>=N0, whose
  J-block frequencies on each interval of length at least eta*N are fair
  within relative tolerance rho satisfies
  ||G_w(p)-N R_w(pi)||_infinity < epsilon*N for every pi in Pi.
  Appending zeta gives one common normalized terminal rate vector.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_proof|_proof]]: Finite phases, tied tangent maps, group envelopes, and a large-seed deterministic transfer.

***

The [proof](_proof.md) derives the deterministic conclusion from
[[../library/bousch_mairesse_2006_uniformly_topical/_index|the published backward spectral theorem]],
checking uniform topicality, measurability, and bounded recession distance.
It retains every tie between equal rates. A large phase seed controls all
prefixes. No earlier qualified sparse-counter theorem is a premise.

Author-recorded, tier 0; no independent examination is retained.
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|The length-plus-counter obstruction]] consumes this statement.
Its evidence also checks finite tangent identities and tied-policy
counterexamples, which do not certify this limit theorem.

## Roadmap

The stated finite-phase uniform-rate transfer theorem is closed at author standing (tier 0, consuming the published Bousch–Mairesse 2006 backward spectral theorem; no independent review or Lean formalization). Downstream proper-interpretation constructions beyond [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281]] remain open.
