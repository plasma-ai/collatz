---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence
desc: Exact record and offset controls, ten complete ordinary trajectories, literal valuation-clock resets and the full finite three-ascent cylinder box.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/main.py
```

The default runs the complete declared finite coverage, with no reduced
quick mode. Allow about a minute. It uses only the repository Python
environment, integers and exact fractions, with no network or Lean build.
The entry point uses `Checker` and propagates failed obligations under
optimized Python. It writes no outputs or cached success records.

The exact inputs are the word formulas, seeds and parameter grids in
`util/checks.py` and `util/three_runs.py`; no disposable search log is an
input. The existing ordered-cylinder implementation at
`ordered_capacity/evidence/util/model.py` supplies only the independently
stated full-depth occupancy tests. Its path is resolved relative to the
checker, not the current working directory or a private checkout.

The checked clauses are:

- Wrapped gain identities and comparisons of the same physical row at
  distinct records; all retained multiplier-three native offset controls
  are flat at every record. The negative and multiplier-five controls
  satisfy their literal equations without a unit exclusion being asserted.
- The nonunique 10-letter record word, the 109-letter modified offset
  recipe with its complete phase/count list, the mixed 78-letter word,
  and the 306-letter spacing counterexample. The latter's minimum, gaps,
  rank minorants, defect bound, depth, exposure and nonintegrality are all
  checked. Its actual ordered-cylinder assignment fails.
- All five eligible offset-five/offset-59 controls are rejected after unit
  normalization and accepted as integer offset cycles. The large-offset
  cycle through one refutes only the offset-independent source bound.
- Ten named ordinary trajectories are followed to one, with exact gains
  bounded by $6n^2$. The stated restricted ascent bounds are checked on
  their qualifying prefixes. The proof that gain decreases thereafter
  supplies the all-time conclusion for these starts only.
- Four literal reset words, at $t=35,53,87,151$, raise the clock from five
  to $18,36,70,134$. Four repeated-word tests verify the divisibility
  budget. Their source gains do not refute the global ordinary bound.
- All $64^3\cdot5^2=6,553,600$ three-ascent cylinders are tested, with
  both exact maxima pinned to explicit sources. The 225 specified sample
  paths and the maximizing path are followed row by row, and their least
  source is also reconstructed from the unshifted affine numerator.

This is author evidence for L10315-L10319, with L10318 remaining open.
The universal statements proved in prose are not inferred from finite
tests. No independent verification tier, uniform source bound, flat-cycle
exclusion or proof of the cycle target follows from this executable.
