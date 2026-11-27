---
name: theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction
desc: "No finite cover by fixed exit/head shadow productions covers all sufficiently long q=1 packets."
tags: []
sources: []
id: L5869
statement: |
  For every j>=0, gamma_j=-1-3^j/2^(j+2), the shadow of p o^j at -3, has no guard-valid inverse word reaching -1. If a guard-valid inverse word reaches -3 (or reaches -4 and is followed by V), with counts e,f, then R=(2^e/3^f)*(3^j/2^(j+2))*(9/8)^ceil((f-j)/2)>=1. The empty exit at -3 likewise has no productive return of either type. Consequently no finite list of fixed forward exit words and fixed inverse heads followed by the L5867 budgeted -1 or -3 cycle tails captures all n=8^t-3 for sufficiently large positive integers t. Indeed sufficiently large t=2^K escape every such list. This does not exclude recursive productions with variable word lengths, other companions, extra actual ternary reserve, or later exits.
status: proved
tier: 0
depends_on: [L5867]
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:21:25Z
---

# theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/_proof|_proof]]: Complete author argument for L5869 at its stated scope.

[[theory/models_computation/recursive_capture/L5869_fixed_exit_shadow_obstruction/evidence/_index|evidence/]]: Executable author replays for L5869, with explicit finite domains.

***

The [author proof](_proof.md) establishes the stated scope. No independent
verification or formal proof is claimed.

**Dependency role.** [[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_index|L5867 defines the budgeted shadow productions and their exact price]].

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/_index|shadow capture construction]] explains the
conditional productions, rejected finite cover and remaining original-preserving
outer rank. The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|shared executable evidence]]
replays the stated finite domains; it does not replace the infinite argument.

## Roadmap

The stated author argument is complete. Universal capture and termination
across actual exits remain open.
