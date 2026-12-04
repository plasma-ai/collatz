---
name: theory/g0_cycles/L8566_logarithmic_survival_loss
desc: "Actual canonical pairs refute a uniform four-log-period optimal deletion-loss bound."
tags: []
sources: []
id: L8566
statement: "For every pair of nonzero original canonical forms with nonzero leading gap coefficient on a PS source of period K, the literal at-most-24-unit expansion with actual divisors has a zero-subsum-free residual with the same total whose largest term is at least K^(-4) times the largest term of the full expansion."
status: refuted
tier: 0
depends_on: ["L2317", "L2322", "L2324"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:19:45Z
---

# theory/g0_cycles/L8566_logarithmic_survival_loss

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8566_logarithmic_survival_loss/_refutation|_refutation]]: Actual canonical pairs refute a uniform four-log-period optimal deletion-loss bound.

***

For every pair of nonzero original canonical forms with nonzero leading gap coefficient on a PS source of period K, the literal at-most-24-unit expansion with actual divisors has a zero-subsum-free residual with the same total whose largest term is at least K^(-4) times the largest term of the full expansion.

[[theory/g0_cycles/L8566_logarithmic_survival_loss/_refutation|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted.

## Roadmap

The stated counterexample is complete. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324 supplies only the algebraic expansion with actual divisors]]. The counterexample uses no external S-unit inequality.
