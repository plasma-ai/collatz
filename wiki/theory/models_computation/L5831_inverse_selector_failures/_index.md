---
name: theory/models_computation/L5831_inverse_selector_failures
desc: "Complete smaller-orbit unions show permanent branch loss under saturation and failure of an exit-only inverse selector."
tags: []
sources: []
id: L5831
statement: |
  For the literal index map S, the least nonnegative inverse ancestor of
  637 is 637, whereas the least inverse ancestor of 717 is 223.
  The word UV maps 717 to 637 and PVVUVVVVV maps 717 to 223.
  Thus forcing the within-reserve minimum first can lose a smaller endpoint
  even with unlimited subsequent inverse depth. Separately, for n=93,
  S^2(n)=105 has no inverse ancestor below 93, while the first forward
  meeting of n with the complete smaller-orbit union is S^4(n)=39.
  For q=12,60 and r=1,...,4, n=q*8^r-3 likewise has no smaller owner
  at its packet exit S^(2r)(n), and first meets the complete smaller-orbit
  union at time 2r+2.
status: proved
tier: 0
depends_on: [L5822]
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5831_inverse_selector_failures

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5831_inverse_selector_failures/_proof|_proof]]: Complete certified finite unions turn missing owner states into all-depth inverse exclusions.

[[theory/models_computation/L5831_inverse_selector_failures/evidence/_index|evidence/]]: Complete terminal-certified unions for permanent saturation loss and eight packet-exit failures.

***

These are complete finite union exclusions, hence exclusions at every
inverse depth. They distinguish a failed inner comparison from a failed
choice of meeting. The conditional calibration of
[[theory/models_computation/L5822_ranked_inverse_budget/_index|the complete smaller-orbit oracle]]
is used only after each smaller trajectory has actually been certified.

The [[theory/models_computation/L5827_reserve_boundary_window/_index|boundary window]]
repairs branch loss within a finite budget. The fixed-meeting obstruction
still requires moving the forward spine; no bound on the number of such
moves follows from these examples.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5831_inverse_selector_failures/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
