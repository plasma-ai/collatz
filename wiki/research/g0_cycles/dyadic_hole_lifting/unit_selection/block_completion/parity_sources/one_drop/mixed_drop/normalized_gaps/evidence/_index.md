---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/evidence
desc: "Exact literal words, response counterexamples and canonical endpoint cancellation replay."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/evidence/main.py
```

The full deterministic check takes approximately one minute, depending on the
host. It uses exact integers and fractions, the shared Checker, and the
repository Python environment. There is no reduced mode. All obligations
remain active under optimized Python. Disposable output is written only to
`output/`. Required literal input words and selected rational witnesses are
in `assets/literal_inputs.json`; all other output is recomputed.

The replay covers 861 single-block response predictions, joint changes,
the 64-completion planar-cylinder failure, the five-block offset failure,
actual closing-polynomial identities, 2,858 synchronized nonzero endpoint
residuals, 439,103 upper-ratio collisions including 23,202 long returns,
35,728 return-height ratios, and 93,419 lower-barycenter ratio comparisons.
Among the last comparisons, all 66,223 matching actual amplitudes give zero
gaps. Four native control cycles and the small mixed-type exceptions are
rebuilt. The precise domains are executable in `util/` and checked by the
entry point; assertions about asymptotic onset, probability bounds, source
theorems or L526 are outside this finite coverage.
