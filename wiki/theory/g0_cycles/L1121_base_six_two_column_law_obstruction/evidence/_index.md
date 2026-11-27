---
name: theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence
desc: "Exact shared-carry realizations, all-weight rank minors, a positive inequality certificate, and the signed, multiplier, forcing and rational controls."
tags: []
sources: []
created: 2026-10-24T22:09:58Z
updated: 2026-10-24T22:09:58Z
---

# theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence

[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/_index|..]]

[[theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1121_base_six_two_column_law_obstruction/evidence/main.py
```

Default and `--quick` have identical coverage. The entry point uses Python,
SymPy and `tools.Checker`, with integer, rational and polynomial arithmetic.
It normally takes tens of seconds and uses well below 2 GiB. It writes no
files and needs only [rank_minors.json](assets/rank_minors.json), whose two
lists of row and column selectors are exact mathematical inputs. They select
minors of the matrix generated from the displayed tile equations; the checker
recomputes their determinants rather than trusting saved success output.

The complete coverage is:

- All 72 labelled tiles and 432 compatible pairs, including a finite positive
  integer transition realizing each pair at columns two and three.
- The 132-square minor over the polynomial ring and the 129-square minor at
  weight one, with the exact determinants in the proof.
- The coboundary and constant generators, including their independence at the
  two cases used by the dimension argument. The proof supplies the elementary
  injectivity argument for every weight other than one.
- The positive left annihilator at weight one, with the weighted input and
  output digit counts that justify it.
- The trivial positive cycle, the negative cycles through \(-1,-5,-17\),
  the positive \(3x-1\) cycles through 5 and 17, the \(5x+1\) cycles
  through 13 and 17, and both retained \((27,17)\) \(3x+5\) cycles.
  Every digit and signed carry follows from exact prefix residues.
- The positive rational \(3x+1\) cycles through \(187/5\) and
  \(347/5\), through eight boundary positions, with a ninth tile to evaluate
  the two-column terminal flux. Their terminal carry vectors are nonzero.
- The local identities and cyclic boundary cancellation for a basis of the
  classified laws at weights one and six. For the different multiplier and
  forcing controls, the carry-independent formula extends the laws to their
  own tables; this does not claim to classify those tables' law spaces.

The symbolic certificate supports the all-positive-weight rank conclusion,
unlike a finite sample of numerical ranks. The finite cycle checks are controls,
not a census or an exclusion of other cycles. No independent verification or
cycle-exclusion theorem is supplied by this entry point.
