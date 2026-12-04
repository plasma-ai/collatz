---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence
desc: "Deterministic exact checks of energy certificates, original-numerator witnesses, selection failures, return transfers and native controls."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py
```

The full default run uses Python integers and fractions, the repository's
`Checker`, and the retained `assets/witnesses.json`. It needs no network,
Lean build, external data or temporary inputs. It is intended to complete in
under a minute on an ordinary workstation. All failed obligations produce
nonzero exit status, including under `python -O`. Outputs are disposable;
there is no cached success input or expected hash.

## Checked domains

- All 1004 mixed binary interleavings of the two retained 17-step blocks with
  block counts 2 through 9, evaluating the original full numerator vector.
- The three fixed odd-weight witnesses, all 1000 odd geometric scales below
  2001, the exact rational tail reduction, and the complete strict-cone search
  through its first witness at height 413.
- All 252 closed walks of lengths 2 through 12 on the three-weight graph,
  its common interval, and its exact thin-instance obstruction.
- The complete 41-step thin source, its full-list minimum and minimum positive
  gap, and its literal weighted calibration; the explicit saturation formula
  on all 1944 nonintegral positive words with lengths 2 through 7 and weights
  from the minimum positive-conductor weight to one above it.
- Universal-contraction and exact-zero weight formulas on the corresponding
  positive word cells of lengths 2 through 6. All four native cycles and the
  terminal cycle at repetitions 1, 2, 3, 5, 8 and 20; two unequal-state joined
  native controls; two short native weighted zero controls; dilute one-block
  sources of lengths 2 through 100.
- The two equal-conductor finite-fibre counterexamples; the even-image formula
  on 21393 positive-conductor words on exponents 1 through 4 of lengths at
  most 7; exact finite thresholds used with the qualified L328 input.
- All 48264 legal first-passage transfers at lengths 2 through 13 and minimum
  weight; the 120336 first-passage words of lengths 2 through 14 and the four
  smallest positive-conductor weights; fixed ordinary overshoot examples and
  the complete 194-transfer offset-control cell.
- The full-rotation height and trace bounds on 10270 words of lengths 1
  through 8 and the three smallest positive-conductor weights, all 35 words
  in the exceptional cell, signed-margin examples, terminal repetitions,
  thin proper-return guards and the nonthin 1071 example.

## Scope and inputs

The infinite energy, saturation and graph claims use their written proofs;
these finite domains test the formulas and witnesses. The all-scale rounding
refutation uses the exact tail inequality plus the exhaustive finite remainder.
The trace and one-block reductions use the stated L328 premise, whose published
theorem is not proved or numerically certified by this program.

The fixture file records exact words and expected rational witnesses derived
from the stated source recurrences and the four native cycles. Helpers in
`util/core.py` reconstruct the source and compile literal vectors. The energy
tests and return-transfer tests are grouped separately in `util/energy_checks.py`
and `util/transfers.py`; `main.py` runs every required group. No independent
verification is claimed by sharing this author-written implementation.

`assets/README.md` describes the files in `assets/`.
