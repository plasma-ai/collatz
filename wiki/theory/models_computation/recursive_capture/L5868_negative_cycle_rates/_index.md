---
name: theory/models_computation/recursive_capture/L5868_negative_cycle_rates
desc: "Only the fixed point -1 has a negative-cycle inverse rate strictly better than the ou packet."
tags: []
sources: []
id: L5868
statement: |
  For every negative integer cycle of the literal first-return map S, let F be its total #o+#u and E its total #o+2#u+2#p over one period. Then E/F>=1. The only cycle with E/F<3/2 is {-1}, with E/F=1; the only additional cycle with E/F<=3/2 is {-3,-4}, with E/F=3/2. Every other negative integer cycle has E/F>3/2. This classifies the rates of possible periodic inverse tails, not the basins of all negative integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# theory/models_computation/recursive_capture/L5868_negative_cycle_rates

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5868_negative_cycle_rates/_proof|_proof]]: Complete author argument for L5868 at its stated scope.

***

The [author proof](_proof.md) establishes the stated scope. No independent
verification or formal proof is claimed.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/_index|shadow capture construction]] explains the
conditional productions, rejected finite cover and remaining original-preserving
outer rank. The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|shared executable evidence]]
replays the stated finite domains; it does not replace the infinite argument.

## Roadmap

The stated author argument is complete. Universal capture and termination
across actual exits remain open.
