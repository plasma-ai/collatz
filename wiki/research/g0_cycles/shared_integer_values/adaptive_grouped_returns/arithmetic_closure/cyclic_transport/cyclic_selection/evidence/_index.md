---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/evidence
desc: "Exact exhaustive inverse-basin carries, finite chart identities, closed source words, selected-phase sections and native controls."
created: 2026-10-29T17:40:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/evidence

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by
`wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/evidence/main.py`
from the repository root. The standard-library integer/Fraction replay uses
`tools.Checker` and the neighboring `chart_components/evidence/util/core.py`.
That shared helper resolves the seven retained source words and their assets
by repository path. No private files or cached successes are used.

The full check exhausts all 99 suffix cases of the inverse-basin carry proof,
reaching 293357 memo states in total and at most 186901 in any case. A state
limit raises an error rather than reporting exclusion. Removing exactly the
unit-coefficient filter recovers the missing-43 control, and an independent
fraction enumeration at exponents at most five gives 1204 source sums,
162 solutions before the filter and none after it.

It also checks the seven H/M identities, deterministically constructs the
61-letter repair and 183-letter slope-only counterexample, tests all selected
minimum windows, reconstructs literal paths for depths 1..12, checks the
affine algebra on 234 sample words, checks the U-chart tail and 63 specified periodic companion ratios,
and retains fourteen native controls,
the 27 transient and the known forcing-43 cycle. The 61-letter word is the
explicit floor-difference construction on the owner page; the 183-letter
word is three copies of the retained coprime-contents word with its first
two entries swapped. These exact inputs are constructions, not cached logs.

Expected runtime is under two minutes in one process with less than 4 GiB.
The full replay passes with 53 grouped checks. All failures remain failures
under Python optimization. The infinite implications require the prose
reductions, which remain author-recorded without independent review. The
replay gives no uniform integer-source supplier or proof of L526.

`util/README.md` describes the files in `util/`.
