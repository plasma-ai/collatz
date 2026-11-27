---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence
desc: "Exact full-conductor identities, the compact balanced witness and bounded sum-cycle searches, with ordinary and changed-map controls."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:28:26Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py
```

The default driver recomputes every declared check. It uses Python integers
and fractions, the repository's shared `Checker`, the neighboring held
`source_clocks/evidence/util/units.py`, and an installed C++17 compiler.
Allow a few minutes and 4 GiB. `--quick` omits the height-20 finite start
scan and the ten 20-million start scans; it explicitly reports that reduced
coverage. It still checks the retained cycle inputs, but does not claim
that they exhaust those seed domains.

The complete denominator comparison covers 1209 positive rational returns
for multipliers 3 and 5 and forcings 1, -1 and 59, plus three named
controls. A second affine implementation checks 2000 literal patterns,
every phase, the forcing-59 ordinary pair and the composite-height order
counterexample. The changed-map cycles and the local (213,35) transition
are replayed. The long height-31 orbit and its kernel identity remain
held premises; only their new normalization arithmetic is tested here.

`assets/balanced_witness.json` is the compact H42 input and its exact
certificate fields: parameters, modular matrix, positive unit bound and
138-letter sum prefix. All fields are recomputed. The word of length
2t is never expanded. `util/balanced_kernel.py` proves its numerical
obligations by rational logarithm enclosures, exact Euclidean matrix
recursion, 2068 direct small ordered-product comparisons, and literal
small-word checks. The universal balanced-prefix and primitivity arguments
are in [[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_refutation|the refutation]].

`assets/period_cases.json` retains exact cycle witnesses and bounded-period
parameters for the stated ten heights. The full driver compiles
`util/sum_deep.cpp` into ignored `output/`, traverses every specified odd
start, checks for overflow or unresolved paths, and compares fresh process
output with those inputs. It does not read a saved success log to establish
coverage. The Python checker independently verifies the cycle transitions,
actual denominators, largest exponents and the elementary bounded-period
reduction. The complete scope and the first uncovered pairs are stated in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height|the sum-height account]].

All outputs, including the compiled executable and generated JSON, go to
ignored `output/`. No private path or external data is required. Failures
raise an exception or return nonzero even under optimized Python. The
universal proofs have author standing only; finite success does not prove
SH, SC, the ordinary-source exclusion or a period bound beyond the listed
ranges. No independent or Lean tier is asserted.
