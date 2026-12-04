---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence
title: "Evidence for inverse-history reserves"
desc: "Optimization-safe integer checks replay compatible cylinders, root guards, periodic creation and exact native Hankel examples."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Evidence for inverse-history reserves

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py|main.py]]: ...

***

## Contract

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py
```

Default and `--quick` both run all seven legs. `--part` selects one named
leg and reports only that scope. Runtime is about half a minute, depending on
the machine; memory is modest. Arithmetic is Python integers and Fraction,
with exact modular inverses and Bareiss determinants. The only dependencies
are the repository Python environment and its Checker helper. Every failed
check produces a nonzero exit, including under `python -O`. No network,
external optimizer, private input or Lean build is used.

## Checked clauses

- `joint_domains`: all 2046 words of lengths 1 through 10 and their 20480
  cuts, inverse residues, signed clock edges, the native 9888 narrowing
  counterexample, periodic real shadows, difference reconstruction, and
  the four signed/quinary control cycles.
- `root_compensation`: actual inverse roots and literal parity/halt guards
  for all words through length 10 in the first two block maps and 8 in the
  third, plus the exact power inequalities giving raw payments 80 and 90.
- `hankel`: exact column elimination at orders 2 through 6, finite-field
  trace/correlation and determinant examples at k=2,3,4,5,7, their native
  finite realizers, and the exact Hadamard-factor minimum.
- `periodic_budget`: all words through length 6 at repetition counts
  1,2,3,7,20, and the literal 128-block Thue-Morse first test.
- `template_credit`: actual root counteredges for K=1,...,6 and exact
  comparison of the online statistic with its valuation definition.
- `guarded_period`: constant, alternating, mixed and Thue-Morse fixtures,
  the supplied small arithmetic chains, negative-credit and ledger identities,
  both guard outcomes at small caps, the quadratic guard and the explicit
  quadratic-growth family.
- `added_guards`: the two additional native languages, constant and
  nonconstant fixtures, actual inverse roots, both small-cap branches and
  the specified quadratic guard. The 9/8 halted source u=7 is excluded.

The exact roots, quotients and determinant inputs in `assets/fixtures.json`
are mathematical witnesses produced by the displayed source-cylinder and
finite-field constructions. The driver regenerates and checks them; it does
not trust a cached success report. Disposable outputs go only under ignored
`output/`. The finite input grids and words are specified in the retained
implementation, so an ordinary clone can reproduce every quoted test.

## Limitations and verification record

These are author checks. The universal implications are proved in
L9908-L9912 and the surrounding mathematical pages, not by extrapolating
these finite tests. No all-input root-credit floor, block exclusion or
Collatz solution is certified. Both small-cap guard outcomes are exercised;
the quadratic fixtures all exit, so they do not establish the unproved
failure-branch floors. There is no independent review or formal verification.
