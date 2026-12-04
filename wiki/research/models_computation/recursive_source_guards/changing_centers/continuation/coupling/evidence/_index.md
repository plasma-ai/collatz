---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence
desc: "Exact native witnesses, two inverse-cut encodings, complete bounded inverse trees, and finite block and digit checks for the scoped coupling results."
tags: []
sources: []
created: "2026-10-28T20:15:00Z"
updated: 2026-10-28T20:22:49Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence/main.py
```

The default run is complete and takes about a minute on a laptop. It uses
exact Python integers and fractions and the shared Checker, with explicit
failure paths that remain active under optimized Python. No external paper,
private scratch input or Lean build is required. Additional accessibility
examples use a fixed pseudorandom seed, so the run is deterministic. The current
author replay passes all checked predicates; this is not independent review.

The compact assets have mathematical, rather than chronological, roles:

- `forward.json` retains (j,t,d) witnesses for every j from 0 through 399.
  Source and donor native parity words, coefficient equality, the preceding
  trap, and original affordability are recomputed from modular powers.
- `reverse.json` retains the 47 inverse-word certificates selected from
  that same parameter range. Each word is replayed natively, with exact
  integrality, positivity and unchanged-original price inequalities. The
  prefix-free ternary guard union has exact density 6388519573/94143178827.
- `first_centers.json` retains five prescribed original j values, their
  resonance indices, exact valuations and subsequent payment witnesses.
- `digit_comparators.json` retains eight actual 2048-bit powers and their
  finite steered comparison residues, with all changed positions and
  low-order statistics. Every comparison path is replayed against every
  donor |d|<=128. None is claimed to be an infinite positive survivor.

These inputs were found by finite searches; the checker verifies them
without trusting search summaries. It also repeats the bounded inverse
searches whose failures are reported: the common 24-ternary-digit tree,
the coefficient-512 panel, and the coefficient-8192 tree for j=0.
Depth or node exhaustion cannot count as a successful exclusion.

`util/cut.py` reconstructs every inverse state through depth 34 using
integer numerator states and direct rational affine states, comparing
the full sets at every depth. It checks the complete 38,567-state cut,
its low-coefficient states and the finite positive-orbit predicates used
by [[theory/models_computation/source_elimination/L10017_mixed_finite_guard_obstruction/_index|L10017's all-depth argument]].
That extension is a separate mathematical proof; the computation alone
does not imply an all-depth result.

Other checks cover native trap preimages, positive-integer transitions,
finite accessibility control words, exact holding-word counts, rational
Lyapunov constants, the j=37 bank-minimum counterexample, the actual j=0
potential increase, all words through depth 16 for both additional block
systems, the broadened native inverse guard and positive control cycles.
Repetitive integrality checks are not a measure of proof strength. The
substantive coverage is the stated domains and complete finite constructions.

No finite check establishes payment for every j, general entry, an
all-original cumulative charge, or any of the three block exclusions.
The proof of [[theory/models_computation/source_elimination/L10016_haar_affine_absorption/_index|L10016's Haar conclusion]]
is analytic and is retained separately from this finite evidence.
