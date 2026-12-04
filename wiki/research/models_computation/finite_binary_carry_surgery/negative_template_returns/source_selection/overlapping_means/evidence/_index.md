---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence
desc: "Exact original-source cyclic witnesses, peak coefficient checks, forced residues, boundary states and exhaustive finite ternary entrances."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence/main.py
```

The default and `--quick` check the same domain; expected runtime is
under ten seconds. The entry point uses exact Python integers and
`fractions.Fraction`, plus the repository `Checker` and argument parser.
All required words, offsets and weights are explicit constants in the
checker and in the mathematical pages. Nothing reads scratch files,
cached success output or external services. The obligations remain
active under `python -O`.

The checked clauses are:

- All three ternary carry identities and every displayed local-peak
  identity, checked by all coefficients, plus unit residues 683,897,854
  modulo 1024 and the source row 1538 that pays the size guard.
- Zero-move and odd-run peak and carry coefficients for j=1 through 10.
  The written proofs, not this finite range, establish all j.
- The full offset-five arrows and every synchronization cut of the
  stated minimal counterexample, the j=3 and phase-coincidence controls,
  an unpaid denominator-five formal output, and the exact offset-1319,
  offset-269 and offset-13 merged-mean examples.
- The complete period-15 and period-39 ternary source/output constructions,
  with physical parities, original offsets, cyclic boundaries and maxima.
- The finite boundary automaton for the no-00/no-111 tile and common
  letters, checking every input permutation and reachable state.
- All three-phase index multisets of the offset-295 source. Every
  integral entrance is followed to a cap violation or repeated state;
  there is no imposed clock cutoff. The denominator-nine repair is
  reconstructed from five actual source phases with total weight nine.
- Every primitive cyclic word of lengths 3 through 16 avoiding 00 and
  111, with positive determinant and 2K>N, at its least ordinary positive
  offset. The domain has 22 sources. The native entrance test finds no
  strict cycle from 1554 integral distinct-phase entrances or 3495 when
  phases may repeat. No larger domain is claimed.
- The named sign, multiplier, rational, terminal and offset controls;
  the negative-seven chart coefficients and exact failed local peak;
  and both signs of the literal unit local sum change.

The wrapper entry points of L8431 through L8435 run this same public
checker. Passing it is author evidence only. It supplies no universal
source-selection theorem and no independent verification tier.
