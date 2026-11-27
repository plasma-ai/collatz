---
name: research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence
desc: "Exact replay of companion algebra, complete source-marker repairs, sparse counterexamples and the rank-cell conductor filter."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:33:27Z
---

# research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence

[[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|..]]

[[research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|complete-source sketch]],
including the finite clauses used by L9078–L9082. It provides no independent
review, ordinary-source coverage, or proof of L526.

## Reproduction and inputs

From the repository root, in the prepared project environment:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/main.py
```

The default is the full deterministic check, taking several minutes. The
optional `--section algebra` and `--section markers` run explicitly partial
sections; both together have the default coverage. There is no quick mode.
The implementation uses exact Python integers and `Fraction`, with the
shared `tools.Checker` and explicit exception checks that remain active
under optimization. Every failed obligation gives a nonzero exit.

Required inputs are:

- `assets/marked_witnesses.json`: nine explicit source words, target words,
  initial rational phase coefficients and scalar constants. These are
  construction witnesses; all claimed identities and ranks are recomputed.
- `wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json`:
  the canonical 206 retained source classes in 77 cells, including repeats.
  The algebra section tests the supplied pairs; the marker section constructs
  its own strict primitive-root target and repeats it back.
- `wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json`:
  the exact 306-letter binary source. Its counts, gcd, native phase values,
  positivity and coprimality are recomputed, not inferred from a saved status.
- The explicit finite source words, control cycles, generator ranges and
  connector formulas in `util/`. No random inputs or private files are used.

Derived intermediates and logs are written only to ignored `output/`.
Every intermediate consumed by the entry point is regenerated earlier in
that invocation. No stored success banner is a premise.

## Algebra section

`checks.py` replays 231 exact binomial norms, 2133 raw Kummer closing
identities, 12172 window criteria, the normalized companion examples, and
the complete 8122-word primitive binary count through length 18. Rational
logarithm series certify the arithmetic of the qualified entropy estimate;
they do not establish its finite-floor or published-source premises.

The all-cell replay visits all 206 fixed source/target pairs, checking
every complete divisor, rational multiplier system, singularity, evaluation
charge and original primitive rank. No particular solution of a singular
system is called a unit. `module_repair.py` exhausts all positive compositions
in the three stated first-failure cells and tests each cyclic class.

`unit_languages.py` covers exactly the declared products of at most three
unit generators for the least positive coprime cells through length 16,
allowing non-word intermediate polynomials. `one_block_companions.py`
checks all 441 binary necklaces in positive coprime cells through length
14 against the unique one-block necklace, without a unit-height cutoff.
The control and extra-check modules retain normalized/raw formula failures,
the all-unit small-cell counterexample, repeated counting regimes, the
module separator, the seven pole and four explicit connector fixtures.

## Marker section

The first asymmetric failure search stops at its specified 18-letter word.
The next probe exhausts the repaired signed dictionary on that same word.
All 206 retained classes receive an independently decoded strict marker,
including 38 repeated presentations with original primitive ranks.

The long-word probes enumerate every signed phase multiset of sizes one,
two and three, with all sign partitions and repeated indices. For a nonzero
contrast, every legal dyadic height is tested: the full range is determined
by its actual two-adic valuation. Zero contrast is the explicit base-point
case. The unscaled all-negative cases are excluded only after checking
that this input has minimum greater than twice its forcing.

`blocked_decoder.py` tabulates every parity class for each required shortcut
block. Each entry has exact affine numerator and odd-step count. It accepts
only equality after the entire prescribed number of divisions and odd steps.
Every accepted return is decoded again by the direct odd map. The two
decoders also agree on 8594 separately specified inputs. The mathematical
repetition reduction is in the
[[theory/g0_cycles/L9081_sparse_native_binary_supplier/_refutation|sparse-supplier refutation]];
no numerical period cutoff substitutes for it.

`rank_cells.py` enumerates every positive determinant cell of excess at
most the original excess, except the original cell, and computes the whole
gcd/lcm filter. The residue table covers all signed supports of size at
most three and distinguishes actual zero contrasts from nonzero multiples.
The bridge from that finite computation to arbitrary transients and
integral divisions is the
[[theory/g0_cycles/L9082_rank_cell_conductor_filter/_proof|conductor-filter proof]].

Finally, `witness_checks.py` and the fixed witness replay check every
coefficient chart, scalar seam, full numerator charge, independent height
carry, native minimum and primitive rank. Presentations repeated two,
three and five times are rechecked at their enlarged full divisors.
Native signed-three, multiplier-five, negative-unit and positive-unit
boundary controls are included.

## Current verification record

The full entry point passes with optimization enabled. This is an author
replay of the displayed finite domains, not an independent audit. The
uniform identities have written proofs; finite counts are used only at
their exact stated inputs. Neither an ordinary countercycle nor a uniform
ordinary target selector is supplied by the evidence.
