---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence
title: "Exact unit-carry and periodic-height evidence"
desc: "Complete finite core, named integer controls, rational repair examples, and a compact 797-letter witness defeating every primitive periodic height certificate."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Exact unit-carry and periodic-height evidence

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/main.py
```

Expect several minutes and less than 2 GiB. The implementation uses
unbounded integers and `Fraction`; no floating value decides a horizon,
rank, valuation, height comparison or residue. The shared `Checker`
records failure, including under `python -O`. Necessary inputs resolve
relative to this page. Default output is disposable `output/`; an
explicit `--outdir` can place it elsewhere.

## Exact scope

- Constants for the eleven-bit horizon extension, the threshold
  \(k=256\), and both rational information bounds in
  [[theory/models_computation/annular_gluing/L5012_two_window_information_bound/_index|L5012]].
  The universal analytic inequalities rely on its written proof.
- All 1023 nonterminal odd starts below 2048, with complete local
  horizons, rank comparisons and all 5297903 primitive local-period
  forms of their in-horizon words. Every actual source survives the
  sound exclusion test.
- Twenty-eight named starts: returns 21 and 12 at 41 and 27; 7 and 11;
  the three exact G3 witnesses; the four inherited large examples;
  renewal starts \((2^{6k+2}-13)/9\), \(k=1,2,3,5,8,16\);
  \(5\cdot2^N-1\), \(N=21,53,117,245,757\); and
  \(10\cdot2^d-1\), \(d=1,5,10,25,60,120\).
  Their rank windows are complete. The additional period-form tests
  are capped at the first 512 letters, explicitly a partial test for
  large inputs.
- Four full integer control cycles: \(3x-1\) through 5 and 17,
  and \(5x+1\) through 13 and 17. A rank-minimum state fails the
  strict supplier, and the integer-center zero prevents a false
  period-height exclusion.
- Three occupied cylinders and the scaled \(3x+b\) integer cycle
  from the [transfer analysis](../transfer.md). Both the failure of
  the coarse transfer and its exclusion by the absolute unit bound
  are checked exactly.
- Three positive rational repair examples, with returns after 41,
  306 and 1000 steps. `assets/period_repair_examples.json` stores
  their exact sources and return lengths; every orbit is replayed.
  The whole-word-period policy fails for the third source, while
  1290 of its 34191 anchored forms exclude its annulus.
- The complete 797-letter counterexample in
  [[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|L5013]],
  including all 318003 forms, both adjacent odd integers under all
  real horizon and rank constraints, their actual valuations, and
  two exact computations of the least residue.
- Every one of the 1540414 nonterminal odd starts below 3080830,
  including eleven full-horizon exceptions to the stopping-budget
  shortcut, and every core rank, for
  [[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014]].

The switch `--select L5011`, `L5012`, `L5013` or `L5014` runs the
corresponding group used by its local claim entry point. `--quick`
reduces the core cutoff to 2048 and the small period-form census to
odd starts below 128. It never shortens the hard witness or named rank
windows. A quick run does not establish L5014's full cutoff.

## Witness provenance and limits

`assets/period_height_witness.json` contains an explicit odd rational
numerator and denominator, its source-annulus index, and the full closure
word. The replay derives every claimed certificate value from those
inputs; it does not read a cached success report. The source was obtained
from a long irregular rational cycle and then replaced by a nearby
rational in the same complete valuation cylinder. That large cycle
and the discovery search are unnecessary for verification.

The tests refute the stated relaxed coverage and transfer policies.
They do not refute or prove the integer predicate
[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|\(P_{16}\)]],
and they provide no global unpaid-cost bound. All retained claims have
author standing only.
