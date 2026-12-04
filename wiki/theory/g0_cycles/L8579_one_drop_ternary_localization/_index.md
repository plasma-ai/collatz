---
name: theory/g0_cycles/L8579_one_drop_ternary_localization
desc: "High ternary carriers reduce to a short wrap arc with large joint leading and constant content."
tags: []
sources: []
id: "L8579"
statement: "For a fixed original canonical recipe on the one-drop law of width w, put kappa=1+floor(log_3(max(1,w))). Cut after its largest circular support gap. For 2^24(kappa+1)<=r<=k, sufficiently large periods, a realized nonzero form with v3(DT)>=r is exponentially rare, at an absolute rate in r, outside the following residual configuration: its support arc has length L<r/8192, crosses the closing row, has first internal gap at most kappa, and its leading coefficient and full affine constant both have ternary content at least r/2 after actual primitive division. Pair and equal-height fallback cases are covered by the paid alternatives. No bound for this residual joint content is asserted."
status: "proved"
tier: 0
depends_on: ["L8569", "L8572"]
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8579_one_drop_ternary_localization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8579_one_drop_ternary_localization/_proof|_proof]]: High ternary carriers reduce to a short wrap arc with large joint leading and constant content.

***

For a fixed original canonical recipe on the one-drop law of width w, put kappa=1+floor(log_3(max(1,w))). Cut after its largest circular support gap. For 2^24(kappa+1)<=r<=k, sufficiently large periods, a realized nonzero form with v3(DT)>=r is exponentially rare, at an absolute rate in r, outside the following residual configuration: its support arc has length L<r/8192, crosses the closing row, has first internal gap at most kappa, and its leading coefficient and full affine constant both have ternary content at least r/2 after actual primitive division. Pair and equal-height fallback cases are covered by the paid alternatives. No bound for this residual joint content is asserted.

[[theory/g0_cycles/L8579_one_drop_ternary_localization/_proof|The author argument]] supplies the exact hypotheses and deductions. Standing: author-recorded, tier 0; no independent verification, whole-target proof or asymptotic computational certificate is asserted.

## Roadmap

The stated argument is complete at author scope. Its precise limitations and the remaining full-supplier and integer-cycle gaps are retained in the research sketch.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/_index|The one-drop research sketch]] places this result in the strict-or-close route decision. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|The exact finite replay]] preserves the required inputs and distinguishes proof arithmetic from finite tests. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal law, virtual identity and height occupation]]; [[theory/g0_cycles/L8572_one_drop_local_prime_tails/_index|L8572 supplies single-prime local tails and local small-norm projection]].
