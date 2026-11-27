---
name: research/g2_divergence/div/index_fixed_record_identity_l169/doors
desc: |
  Doors of L169: the complete Lean port (mechanical ZMod induction,
  Collatz.L169.claim, whose scaffolding L170 can reuse) and two dormant instrument
  extensions -- mass-scale record columns for the 3n-1/5x+1
  drivers, and the pair-collision refinement of the long-orbit
  tail decomposition.
tags: []
sources: []
created: 2026-07-24T01:37:38Z
updated: 2026-11-11T18:08:17Z
---

# research/g2_divergence/div/index_fixed_record_identity_l169/doors

[[research/g2_divergence/div/index_fixed_record_identity_l169/_index|..]]

[[research/g2_divergence/div/index_fixed_record_identity_l169/doors/driver_mass_columns/_index|driver_mass_columns/]]: Dormant door: extend the mass-scale record landscape (the
recorded 2^32 Syracuse column) to the 3n-1 and 5x+1 drivers.
Deliberately not rushed by the source: a 3n-1 mass column needs
its own stop-set/cycle semantics and an independent crosscheck
lane. The deep-scan columns already cover the drivers at
long-word scale and confirm the Syracuse verdict.

[[research/g2_divergence/div/index_fixed_record_identity_l169/doors/lean_port/_index|lean_port/]]: Closed door: the record identity is formalized in Lean as
Collatz.L169.claim -- induction over the orbit list plus ZMod
(p^j) arithmetic -- and L170 can reuse the same scaffolding. A
port alone raises no tier; this door records the route.

[[research/g2_divergence/div/index_fixed_record_identity_l169/doors/tail_kappa2_refinement/_index|tail_kappa2_refinement/]]: Dormant door: refine the long-orbit-tail decomposition with a
(pair-collision x window-sum) matrix. The recorded residual --
conditional concentration gap ~0.30 at matched letter collision
-- is structured as imperfect proxy-matching predicts; the
candidate mechanism is block-length >= 2 letter correlations
(an entropy channel), not coset confinement. Named by the
source as the natural refinement; never queued.

***

The Lean port is complete (`Collatz.L169.claim`); L170 can reuse its ZMod
scaffolding, though its own content needs its own formal proof. The
two instrument extensions are dormant -- reopen only with a consumer
that needs mass-scale driver columns or the tail residual's mechanism.
