---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence
desc: Exact reconstruction of row zones, adaptive-depth failures, scalar counterexamples, rank identities, and literal forward/inverse gluing with separate arithmetic checks.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:24:56Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/main.py
```

The default runs all declared finite checks; there is no reduced quick mode.
Allow a few minutes for the full exact row-zone coverage. The largest
retained word has 15601 exponents. No external packages beyond the repository
environment, optimizer, network access or Lean build are required.

`assets/constructions.json` contains exact scalar words and deterministic
recipes for the two literal-path witnesses. The other word inputs are the
parent threshold evidence's `closure_words.json` and the ordered-capacity
evidence's `packing_words.json` and `bridge_words.json`. Paths are resolved
from the checker files. The literal recipes regenerate the full exponent
words and assignments; no discovery search output or cached success is used.

The checked clauses are:

- All 86 declared row-zone instances split into seven noninteger flat words
  and 79 steep words whose forced forward pattern misses $[1,H)$. Every
  steep joint record-zone modulus exceeds $2^{164}H$.
- The ten-word depth sweep has the stated adaptive-rule shadows and pure
  rank failures. Literal positive-forcing controls remain feasible, while
  the negative controls violate contraction.
- All three scalar words have the stated denominators, residues and zero
  sums; the simultaneous-zero word is flat. The retained words exhibit both
  signs for each scalar. Global rank identities and gap bounds hold on all
  ten literal controls, the normalized offset-five 17-cycle, and the two
  specified large-gap rational packing words.
- Both multiplier-five constructions satisfy every full-depth class and
  interval, rank gap, first-collision condition and unique-record condition.
  Their nonliteral rows have the stated support and counts. A separate
  implementation in `util/recompute.py`, using no cylinder routines, checks
  these properties and the fixed-coefficient stability inequalities.
- The first-collision empty-cylinder witness and three ordinary
  multiplier-three calibrations fail for their stated reasons. All 47,645
  inverse-completion cases satisfy the two literal rows and prescribed
  total; the terminal divisibility counts are checked. The minimal-total
  coupling test covers exactly inverse lengths 2 through 200 for both
  specified forward paths.

Every mathematical guard survives optimized Python. All obligations use
integers or exact rational arithmetic; decimal diagnostic fields are never
consumed. The entry point uses the shared `Checker` and returns a nonzero
exit on any failed obligation. It writes no success cache or generated assets.

This is author evidence for
[[theory/g0_cycles/L2626_exact_row_zones/_index|L2626's finite classification]],
[[theory/g0_cycles/L2627_forced_window_injectivity/_index|L2627's control arithmetic]],
[[theory/g0_cycles/L2628_least_residue_scalar_nonvanishing/_index|L2628's explicit counterexample]],
and [[theory/g0_cycles/L2629_literal_path_gluing/_index|L2629's finite gluing witnesses]].
The universal proofs are retained on the claim pages. A second calculation
by the same author confers no independent verification tier. Finite examples
do not prove the uniform ordinary excursion bound, the flat integrality
exclusion, L2625, or the original cycle target.
