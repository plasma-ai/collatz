---
name: theory/g0_cycles/L2931_powered_phase_minimum_descent
desc: "Minimum descent for every powered closed path of the paired phase graph."
tags: []
sources: []
id: L2931
statement: |
  Let C be the 182-state, 681-edge component defined in L2930, with
  source labels s=0,1,2 representing R_s=(1^s,2,2). Suppose a nontrivial
  positive ordinary 3x+1 odd cycle has a paired presentation with label
  word S, and some positive power S^r has a closed path in C.
  Evaluating that path on r laps of the source reconstructs a nontrivial
  positive ordinary cycle whose least odd state is strictly smaller.
  No bound on r, primitive target period, or requirement of a target
  exponent at least three is imposed. No source-coverage assertion is made.
status: proved
tier: 0
depends_on: [L2930]
created: 2026-10-27T15:31:01Z
updated: 2026-10-27T15:51:47Z
---

# theory/g0_cycles/L2931_powered_phase_minimum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2931_powered_phase_minimum_descent/_proof|_proof]]: Minimum descent for every powered closed path of the paired phase graph.

[[theory/g0_cycles/L2931_powered_phase_minimum_descent/evidence/_index|evidence/]]: Exact affine graph reconstruction, universal minimum-bound iteration, small ordinary descents and native controls.

***

**Standing.** Complete author argument and exact finite inequality certificate;
tier 0. The graph supplies a conditional consumer, not ordinary-source coverage.
No independent whole-statement verification is claimed.

**Dependency roles.**
[[theory/g0_cycles/L2930_paired_phase_state_descent/_index|L2930]]
defines the phase graph and its literal affine identities. The
[proof](_proof.md) rederives positivity, ordinary reconstruction and
nontriviality for an arbitrary powered presentation. Its finite certificate
proves strict decrease of the minimum uniformly over every closed path.

The lower-bound iteration has all 182 state bounds strictly above one
at step 94, with minimum 4151/4096. This is an induction-valid inequality
certificate for paths of unrestricted length, not a census of source words.
The small-minimum complement is checked by ordinary descent for every odd
start from 3 through 1801.

The consequence applies to a globally least-minimum countercycle. It does
not substitute minimum rank into other constructions that prove only block
or maximum descent. The [phase construction](../../../research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states.md)
retains the distinct source-language selection problem.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2931_powered_phase_minimum_descent/evidence/main.py
```

## Roadmap

The stated restricted result is complete at author standing. L526 remains open;
unrestricted ordinary-source selection and arbitrary-source coverage are not
consequences of this claim.
