---
name: research/g0_cycles/shared_integer_values/cyclic_transport/evidence
desc: >-
  Exact replay of affine transport certificates, finite placement
  obstructions, supplier tests, relation failures and literal controls.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/cyclic_transport/evidence

[[research/g0_cycles/shared_integer_values/cyclic_transport/_index|..]]

[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_transport/evidence/main.py
```

The full run uses exact integers and fractions, with gmpy2 from the
repository environment for large-integer arithmetic. It takes several
minutes and fits a 4 GiB ceiling. The optional `--quick` omits only
the two large sparse absence checks; it cannot certify their table.
Every failed obligation produces a nonzero exit, including with
`python -O`. The program writes no files.

The code reconstructs each rational cycle directly from its exponent word.
Small words, coefficient supports and finite domains are explicit in
`util/exact.py`, `util/checks.py` and `util/structural.py`. The long
word is read from the existing source asset at
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`;
no private path or cached output is needed. The asset is reused as an
exact input, not as a premise that another check passed.

## Checked obligations

- The [[theory/g0_cycles/L2480_selective_lap_cone/certificates|explicit
  cone certificates]]: small cycles, both mechanical-word comparisons,
  and the eight-occurrence selective long-word identity with a strict
  rational enclosure below one.
- The [[theory/g0_cycles/L2481_cyclic_cone_completion/_index|localization
  criteria]] on all positive ternary vectors of words (1,1,1,4),
  (1,1,3), (1,2,2) and 1^4 2^6. Respective counts without a cone
  rotation are 1 of 40, 1 of 13, 0 of 13 and 151 of 29522.
- Every one of the 96 placements in the
  [[theory/g0_cycles/L2482_universal_two_lap_placement/_index|two-lap
  obstruction]], plus its three-lap repair and the smaller rotation-only
  counterexample.
- The [[research/g0_cycles/shared_integer_values/cyclic_transport/finite_tests|105-word
  census]], all four whole-chain failures, and both all-valuation sparse
  absence domains. The census supports but cannot prove open L2483.
- Exhaustive small comparisons of the trie, dominance and chain algorithms,
  and the signed, changed-multiplier, offset and ordinary-transient controls.
- The [[research/g0_cycles/shared_integer_values/cyclic_transport/failed_routes|failed-route
  witnesses]]: local-context integer lifts, all rotations of two fixed
  templates, adaptive zeros and degenerate expansions at every specified
  cyclic phase, all available adaptive windows in the 42-state transient,
  complete bounded same-label graphs, and exact same-variable pullbacks.

These computations are author checks. The general algebraic arguments
remain in their claim proofs; finite execution does not certify their
infinite quantifiers, and no independent tier is claimed.

`util/README.md` describes the files in `util/`.
