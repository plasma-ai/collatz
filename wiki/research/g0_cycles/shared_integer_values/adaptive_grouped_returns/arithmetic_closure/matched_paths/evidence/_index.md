---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence
desc: "Exact complete words, affine path sections, full counterexample coverage, finite minimum trees and native controls."
created: 2026-10-29T03:20:48Z
updated: 2026-10-29T03:20:48Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/main.py
```

The default is the full deterministic replay. It uses standard Python,
`gmpy2` integer arithmetic and the shared `tools.Checker`; decisions use
only integers and exact fractions. Expected runtime is below two minutes
on the development host. No files are written. All failed obligations
raise or return a nonzero exit even under `python -O`.

The six arrays in [words.json](assets/words.json) are complete padding
words selected in finite calibration searches, not cached results.
`coprime_contents_61` is the L8708 counterexample and height-cover
calibration. `resonance_179` supplies the displayed modulo-17 empty
section and homogeneous strict witness; `sparse_certificates_179` is
a separate admissible calibration with its own strict witness.
`run_zeros_39` supplies exhaustive subrun and full rectangle coverage;
`run_zero_105` supplies the run-two identity; `run_zero_813` is also
checked against its compact 135-group construction. Replaying their
discovery searches is unnecessary.

The entry point checks:

- Complete literal closure, physical positivity, distinctness, actual
  matching, minimum enclosures and missing-43 valuations of every word.
- All 86,736 rectangles of the L8708 source: every content is coprime
  to its common denominator, and all 58,115 exact zeros are plane
  identities. The refutation's CRT argument, rather than a finite
  search for integer points, proves nonempty path sections in general.
- All 33,153 first-path sections of the 39-return source, including
  every eligible one-run subinterval in both matching directions.
- The exact path lattice, coset and direct rational evaluation of all
  1453 odd heights in the displayed closure-height cover.
- Complete finite two-sided minimum coverage through depth four,
  105 prescribed forward cylinders and 18 prescribed two-sided
  words, with literal alternating-sheet physical rows. Depths five
  and six supply attained upper bounds only.
- Direct enumeration of 61,096 residue pairs for 200 fixed small
  congruence systems, and all applicable segment/partition and
  height consumers on eleven native coefficient controls.
- Correct denominator clearing for each displayed new matched
  witness, with the full forcing, contents and image recomputed.

The code does not establish an infinite covering supplier, exclude an
ordinary infinite return trajectory, or provide independent review.
The general lattice and run-zero theorems are proved in their linked
claim pages; finite checks calibrate and test their hypotheses.
