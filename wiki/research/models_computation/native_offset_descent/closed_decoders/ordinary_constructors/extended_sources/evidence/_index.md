---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence
title: "Evidence for sparse and longer-run constructions"
desc: "Exact word identities, all-production coefficient checks, rational controls, compressed resonance and bounded rational minima."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:51:12Z
---

# Evidence for sparse and longer-run constructions

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/main.py
```

The default checks all retained clauses, including complete bounded graphs
for the stated rational minima. It uses exact integers and fractions,
standard-library Python, SymPy for the unit-transfer factorization test,
and the repository Checker, with memory
below 1 GiB and expected runtime of a few minutes. `--quick` omits only
the bounded graph enumerations and unit-transfer census; it retains every check for L9711--L9715
and normally takes seconds. `python -O` retains all obligations. Any
failure produces a nonzero exit. No success cache or private data is read
and the checker writes no files.

## Checked clauses and retained inputs

- `util/sparse.py` and `sparse_witness.py` reconstruct the sparse P/Q
  parameters, every fixed production envelope, grouping identities and
  exact native rational witnesses. Checks for $2\leq h\leq8$ and
  every split supplement the all-parameter prose proof.
- `util/pairing.py` and `pairing_gate.py` reconstruct the R/V parameters,
  actual native floor, return identities and production inequalities
  through $\ell=8$, the isolated-Q witness and the odd-run numerator
  obstruction. Monotonicity in the proof supplies arbitrary $\ell$.
- `util/long_runs.py` reconstructs both complete-alphabet constructors,
  every fixed coefficient bound and the two exact native rational controls.
  `util/mixed.py` reconstructs the mixed prefix, recurring loop and exit,
  and its native rational witness. Finite run checks are supplementary;
  the fixed identities and monotone height argument cover all run lengths.
- `assets/high_resonant.json` specifies the exact 56-node word program,
  root and macro counts. `util/high_resonant.py` independently evaluates
  it with outward dyadic intervals, modular arithmetic and run summaries.
  `util/resonance.py` checks primality, order, and a smaller modular
  witness. No expanded astronomical word is needed.
- `util/polynomial.py` reconstructs the quadratic counterexample and the
  integer polynomial lifts, including their exact decoder and height failures.
- `util/roots.py` reconstructs the eighteen original minima by a finite
  functional graph. `assets/root_candidates.json` gives the further
  candidate words; `util/scope.py` checks their all-type minima, the two
  divisor-class counterexamples, prime-power lift bounds, and the finite
  exceptional domain. These data are inputs, not cached successful verdicts.
- `util/near_mechanical.py` reconstructs the 49426 unit transfers for
  lengths twenty through forty and their 1016 candidate hits. It makes
  no all-type minimality claim for those candidates.
- `util/design_limits.py` and `short_states.py` retain the scoped first
  tests of the failed short designs and the mixed-entry repair. The
  complexity checks read the already retained L9708 word constants by
  repository-relative path. They do not enlarge any source language.

All work is author evidence. No independent or formal verification is
claimed. An ordinary target is recovered conditionally from an actual
ordinary source as the proofs specify; a rational fixture, a local
p-integral cut or a large finite native window does not supply that source.
The inherited signed, coefficient-five, terminal and rational height
controls remain in their original evidence homes. The new coefficient-five
and $3x-1$ substitutions explicitly fail the unchanged longer-run rows.
