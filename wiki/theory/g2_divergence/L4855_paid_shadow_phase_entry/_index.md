---
name: theory/g2_divergence/L4855_paid_shadow_phase_entry
title: A phase repair with its twenty-step original price paid
desc: Five ternary factors forced by the actual past pay a negative-cycle phase, followed by an exact return to the dyadic graph.
tags: []
sources: []
id: L4855
statement: |
  Let T be the positive shortcut Collatz map. Set
  A=11111011100011111100, B=11000111101, V=11110111000,
  X=11000111110110110001010100111010010000010101100110100101101001001011101001100000101000101101,
  Y=11111111111111011001110011000111000011010000000101111000110110001000111110011100000010101100.
  Suppose an ordinary positive n has complete literal tape A B^r X w,
  where r>=0 and w labels an infinite input path from P in L4853's
  dyadic graph. Let v be that path's output label. Then
  m=(334611n-565407437)/33554432 is an ordinary integer with 0<m<n,
  and its complete parity tape is V^r Y v. The orbits of n and m are
  divergent together and satisfy H2 together. Thus this language contains
  no least positive divergent H2 source. The source formula includes all
  twenty input steps in A and uses no new input completion at later cuts.
status: proved
tier: 0
depends_on: ["L4853"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:29:12Z
---

# A phase repair with its twenty-step original price paid

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_proof|_proof]]: The source prefix fixes five and only five available ternary factors, and two explicit identities give a literal positive continuation.

[[theory/g2_divergence/L4855_paid_shadow_phase_entry/evidence/_index|evidence/]]: Two exact word identities, original ternary payment and 64 fixed ordinary paths verify the conditional repair.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_proof|proof]]
gives the original-source formula, all divisibility guards and the exact
return. [[theory/g2_divergence/L4853_dyadic_cycle_repair/_index|L4853]]
is used only for the actual continuation after the finite return to P.
No independent examination or whole-L528 proof is claimed.

This repairs the particular negative-cycle phase behind
[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|the four-choice counterfamily]].
The five ternary factors are forced by the actual input prefix, not added
by selecting another integer. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_phase_selection|general phase-payment calculation]]
keeps its unproved occurrence and actual-return obligations explicit.

## Roadmap

The statement remains a conditional transport theorem for this particular
original output. For the least-source contradiction, its complete original
acquisition guard is already excluded by
[[theory/g2_divergence/L4858_original_coalescent_descent/_index|a different smaller original with an exact common future]],
without requiring this phase's later return word. This does not establish
unrestricted transport for the output in the present statement.
[[theory/g2_divergence/L4857_paid_phase_forward_floor_obstruction/_index|The finite-forward-floor counterfamily]]
delimits a uniform same-cut envelope estimate for that output.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4855_paid_shadow_phase_entry/evidence/main.py
```

The [[theory/g2_divergence/L4855_paid_shadow_phase_entry/evidence/_index|evidence scope]]
is two fixed identities, the whole acquisition, 64 finite ordinary paths
and exact cousin failures. A finite path is not an occurrence theorem.
