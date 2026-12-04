---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence
desc: Exact author replay of finite graph cuts, compact counterprofiles, summable weights, residual failures and capacity prefixes.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/main.py|main.py]]: ...

***

## Entry point and domain

From the repository root run:

```sh
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/main.py
```

The script uses the standard library and tools.Checker. All verdict
arithmetic is integral or rational; it needs no optimizer or network.
It normally completes within a few minutes and below 4 GiB. It uses
explicit exceptions rather than bare assertions, including under python -O.
It writes no retained report and exits nonzero if any obligation fails.

## Complete checks and retained inputs

- Reconstruct all twelve dyadic graphs d=1,2,...,2048, recompute every
  SCC and necessary threshold filter, and cover all 126 surviving
  maxima by fourteen rational duals with U<1/4000. The coefficients
  are in assets/dual_certificates.json; optimizer output and cached
  success flags are not accepted as proof.
- Reconstruct the compact 70-letter counterprofile from its word and
  exact exponent m in assets/counterprofile.json. Check POWER modulo D,
  every N,V row and all small-integer inequalities. Never expand 2^m.
  Redundant retained N,V,D,B values are checked against the word.
- Recompute rational logarithm intervals and cost margins on the nine
  positive-carry cycles in assets/positive_carry_cycles.json, and check
  the stated native multiplier/sign/offset controls and congruent profile.
  These nine witnesses do not prove completeness for their larger graphs.
- Check the residue-prefix implication on 118 words in three finite
  graphs and the rational outer-envelope constant. The symbolic proof
  supplies the general capacity theorem.
- Check all 39 exponent patterns of lengths one to three and entries
  one to three; derive the noncentral width bound exactly and complete
  every required minimum descent through 3142, with at most 51 steps.
  A 10000-step guard fails closed if descent is not achieved.
- Check 2766 terminal-characterization vectors, the exact earlier-loss
  counterexample, 2430 shear vector/scale cases, and the literal rational
  propagation-domain word in assets/rational_word.json.

The check's scope is these statements and witnesses. A successful run
does not prove either uniform supplier, propagation, primitive central
exclusion, or the ordinary cycle target. It is author evidence and supplies
no independent review tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
