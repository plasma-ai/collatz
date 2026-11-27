---
name: research/g0_cycles/nonaffine_words/source_admission/evidence
desc: "Deterministic exact replay of native admission, fold controls, binary carries and nonlinear product-code tests."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:45:29Z
---

# research/g0_cycles/nonaffine_words/source_admission/evidence

[[research/g0_cycles/nonaffine_words/source_admission/_index|..]]

[[research/g0_cycles/nonaffine_words/source_admission/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_admission/evidence/main.py
```

Full and `--quick` have the same coverage. A complete run takes about
half a minute on the development machine; allow a few minutes elsewhere.
The dependencies are the Python standard library, the repository
`tools.Checker` and `evidence_parser`, a C compiler supporting unsigned
128-bit integers, and the retained arithmetic and source bank in the
sibling `native_traces/evidence/`. No network, scratch file, local
archive or cached success is required. Inputs resolve relative to the
implementation files. Outputs and the compiled binary are ignored in
`output/`. Every failure exits nonzero, including under Python `-O`.

The checks support the
[[research/g0_cycles/nonaffine_words/source_admission/_index|source-admission sketch]],
[[theory/g0_cycles/L11647_plus_linked_native_minimum/_index|L11647's complete finite native classification]]
and [[theory/g0_cycles/L11648_bounded_offset_product_code/_index|L11648's finite convergence input]].
They do not establish ordinary coverage or an independent tier.

## Inputs and checked domains

The 164-source bank is the existing exact input at
`wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/assets/plus_sources.json`.
Every used source is reconstructed from its word and forcing before
its literal rows are consumed. Special words are explicit implementation
inputs, including the complete forcing-191 cycle, the three conductor
2428309 controls and the required signed and multiplier controls.

`assets/minimum_forcings.json` is the explicit list of 60 positive odd
forcings from 563 through 2609. It was selected by an exploratory search
for delayed least periods. No verdict from that search is consumed.
The checker derives the exact beta bound for every k<=160, yielding
maximum 6725, then enumerates candidate minima for the least
non-distinguished period up to that cap. The C loop has an exact
rational preflight for 128-bit capacity and a runtime overflow failure;
all returned words and phases are reconstructed with unbounded integers.
It certifies least periods and their cycles, not all larger-period cycles
at a forcing whose smaller period has already been found.

The implementations replay these obligations:

- `first_tests.py` reconstructs the entire forcing-191 period-minimum
  classification, forcing-gcd identities, the 304 signed folds and all
  768 Boolean half cuts. Its minimum proof uses the unbounded-integer
  sibling arithmetic, not the C loop.
- `fold_repairs.py` checks the one-circuit fold, the weighted cubic norm
  counterexample and all 1000 nonconstant ramified five-block words.
  `word_controls.py` checks primitive source domains and literal rational
  targets, including the repeated fixed-point presentation.
- `unit_half_controls.py` checks its 246 explicitly generated cells:
  t=3,...,8, t<R<=48, binomial(R-1,t-1)<=400000, with each eligible
  odd multiplier selected by exact integer root bounds and forcing +1
  or -1. Its absence conclusion is restricted to those cells.
- `same_exponent.py` enumerates the least cancelling exponent of every
  ordered signed phase pair of the specified source, retains those at
  most 10000, and follows all 90 seeds to literal returns. It checks
  the exact segment congruences and different landing periods.
- `backward_grafts.py` checks four actual mergers and their unchanged
  eventual primitive ranks. `carry_folds.py` and `carry_admissions.py`
  solve all cyclic carry seams on the stated cuts, reconstruct the
  missing tape, verify literal targets and check complete determinant
  relaxation on every admitted native output.
- `midpoint_words.py` enumerates all half words and unordered plus-linked
  pairs in the 143 cells t=2,...,10, t<R<=26, 2^R>3^t and
  binomial(R-1,t-1)<=300000. It tests actual carry-set membership.
- `product_codes.py` checks all odd x<100001 for zero-offset rows,
  the exact quadratic inverse, the prime rational discriminants and
  bounded-offset control domains. Its 164 native initial-state tests
  are finite, not ordinary coverage.
- `offset_obstruction.py` checks all 33 even offsets and e=1,...,9,
  proves the remaining valuation tail by exact inequalities, and
  recomputes ordinary convergence of all 8320 odd starts through 16639
  from the fixed point alone. It also checks the resonant and large-input
  literal rows used in the proof.
- `product_prefixes.py` enumerates all 1077120 bounded-offset triples
  before applying its initial guard. `relative_product_graph.py` and
  `unclocked_products.py` enumerate complete finite control graphs and
  the stated ordinary transient domains. A prefix length cap, if reached,
  fails rather than certifying a return.
- `unclocked_rational.py` checks the exact 241132 inverse constraints
  in its 15-phase, clock-through-24, offset-through-32 window. The
  separate all-clock rejection uses the exposed minimum inequality on
  the product-graph page, not this finite search.

All generated tables are regenerated before the driver checks their
coverage counts. Those counts help detect changed domains or skipped
cases; the exact literal checks and the mathematical reductions supply
their meaning. No output JSON is a retained success premise.
