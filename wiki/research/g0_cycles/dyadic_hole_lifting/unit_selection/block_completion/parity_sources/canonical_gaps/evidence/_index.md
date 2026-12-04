---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence
desc: "Optimization-safe replay of stable gap cylinders, full declared windows and affine unit expansions."
tags: []
sources: []
created: "2026-10-27T18:38:32Z"
updated: 2026-10-27T18:42:13Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/main.py|main.py]]: ...

***

## Command and coverage

From the repository root, run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/evidence/main.py
```

The default recomputes all three stable cylinders, five complete 60-label
canonical scans and their 1691 close-gap unit expansions, five additional
named expansions, the small-source reference checks and four integer
controls, regional offsets, both source-law repairs, and the explicit
converse and nonzero-constant counterexamples. Its finite scope is stated
in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/finite_tests|the finite tests]]. The optional --quick omits
the five complete scans and their zero-subsum census and prints that
coverage is reduced. No cached success output is read as evidence.

The entry point uses tools.Checker and launches optimization-safe exact
helpers serially. Every helper failure makes the entry point fail. Integer
and rational comparisons make all mathematical decisions; floating
summaries are descriptive only. It uses the installed gmpy2 dependency,
runs on one core and retains only the low states of the large sources.
Output logs and JSON are ignored and disposable.

## Inputs and ownership

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/_index|PS evidence]] retains full exponent words
and the five named gap presentations. The local assets retain the exact
faster-block word, the one-run exponent redistributions, the three stable
cylinder presentations and enclosures, and declared finite counts. Files
named by input number are read literally; replay does not regenerate them
from their generation seeds. Helpers import the PS literal-source
and original canonical-form definitions by repository-relative path.

The regional minimum certificate checks the block law and positivity.
After five climb blocks every later climb state exceeds x_0; descent rows
decrease when xmin>1. Thus the first twenty and closing rows suffice to
locate the minimum in these retained words. The code checks the required
exact inequalities and every stored state against the resulting minimum.

The evidence supports [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322]], [[theory/g0_cycles/L2323_stable_canonical_gap_cylinders/_index|L2323]], [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324]] and
[[theory/g0_cycles/L2325_long_one_run_strict_pair/_index|L2325]] at their stated scopes. It does not verify Evertse's theorem,
the uniform author proof, an effective height cutoff, all-height
normalization probabilities, the full strict-or-close supplier, or L526.
