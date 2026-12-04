---
name: theory/g0_cycles/L8572_one_drop_local_prime_tails
desc: "Single-prime tails for fixed local forms with the complete closing drop retained."
tags: []
sources: []
id: "L8572"
statement: "On the one-drop law, fix at most six integer coefficients of absolute value at most 2^b, b>=1, on a nonclosing arc of length at most 16b+128, with an optional integer constant of the same bound. For sufficiently large periods and 1024(b+16)<=r<=k, the probability of realization, T!=0, beta!=0 and v2(DT)>=r is at most C*2^(-r/512); the probability of realization, T!=0 and v3(DT)>=r has the same bound. Here beta is the virtual value from L8569. The probabilities are separate single-prime bounds. Every fixed finite family of nonconstant bounded local integer forms has probability O(exp(-cH)) of nonzero norm below a fixed threshold at lower height H, including realized recipes, and its sum over H is uniform in the period."
status: "proved"
tier: 0
depends_on: ["L8569"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8572_one_drop_local_prime_tails

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8572_one_drop_local_prime_tails/_proof|_proof]]: Single-prime tails for fixed local forms with the complete closing drop retained.

***

On the one-drop law, fix at most six integer coefficients of absolute value at most 2^b, b>=1, on a nonclosing arc of length at most 16b+128, with an optional integer constant of the same bound. For sufficiently large periods and 1024(b+16)<=r<=k, the probability of realization, T!=0, beta!=0 and v2(DT)>=r is at most C*2^(-r/512); the probability of realization, T!=0 and v3(DT)>=r has the same bound. Here beta is the virtual value from L8569. The probabilities are separate single-prime bounds. Every fixed finite family of nonconstant bounded local integer forms has probability O(exp(-cH)) of nonzero norm below a fixed threshold at lower height H, including realized recipes, and its sum over H is uniform in the period.

[[theory/g0_cycles/L8572_one_drop_local_prime_tails/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]].
