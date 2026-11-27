---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words
title: Guarded rank and word evidence
desc: Exact finite checks for complete rank branches, ghost bounds, affine-word decoders and endpoint-cone obstructions.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# Guarded rank and word evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py|main.py]]: ...

***

This is author evidence. It assigns no independent verification tier. Run from
the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py
```

The default runs the whole finite check. There is no quick mode. The same
obligations remain active with `python -O`. Arithmetic uses integers and exact
rational numbers. The dependencies are the standard library, the repository's
`Checker` and `evidence_parser`, the local `util` modules and the retained
literal words in `assets/endpoint_meetings.json`. No external service or
machine-local path is needed, and no cached output is read or written. Expected
runtime is under one minute and memory below 1 GiB on a modern CPU.

## Exact scope

* **Local half merger:** all 832 canonical ranks below 10000 satisfying the
  valuation and residue guards; both literal meeting words and their even
  costs are checked.
* **Twin non-domination:** exact minima at `(304,2)`, `(608,1)` and `(770,3)`,
  checked by both the complete rank grammar and a separate raw-T inverse
  recursion. Every one of the 101 canonical ranks below 304 is followed to 2
  under the parent map and until a raw-T repeat. Each trace avoids 304 or its
  first-even endpoint respectively. This finite exhaustive avoidance is the
  certificate used for the all-budget subtree claim; it is regenerated on
  every run. The maximum parent trace has 24 edges. The guarded twin family
  is checked for parameters 0 through 31.
* **Essential noncanonical sibling:** the entire root child list at 11548,
  its cost-seven path to 11392, and the canonical sibling's residual-budget
  minimum 46190. Both exact minima are also checked by raw inverse recursion.
  The affine family is checked for parameters 0 through 31, and its
  three-edge valuation complement for all reserves 0 through 12.
* **Inverse-tree and ancestor fixtures:** twelve edges of the explicit
  inverse backbone and its reserved side roots; all 42 smaller canonical
  sources at 128 avoid the first four displayed actual ancestors, while the
  fifth is 52. The infinite disjoint-subtree assertion requires its separate
  mathematical argument.
* **Ghost bounds:** 369 prescribed inputs at budgets 0 through 8, with a
  raw inverse comparison for all 246 inputs at budgets at most 5; sixteen
  additional inputs with binary valuations 1, 2, 17 and 64. Forty CRT
  first-ancestor instances use budgets 1 through 8 and binary valuations
  3, 7, 11, 31 and 63. They check both complete branches, including the
  strict fractional lower bound for the larger twin; twenty are compared
  with raw inverse recursion. Five exact negative-ghost return identities
  use binary valuations 1, 3, 7, 15 and 31. Uniform ghost bounds rely on
  their proofs, not this finite range.
* **Constant fibers:** the backward recurrence is compared with exhaustive
  forward words through length 13, giving 7769 fiber comparisons. A separate
  complete support census runs through length 18. It checks that the first
  support holes occur at length 14 with the two stated supports, and checks
  the length-18 counts 117815 constants and 281 noninterval fibers. The
  length-28 collision has complete odd-count support `{9,10,11,12}`.
* **First-parent and long-word decoders:** seven exact first-branch fixtures;
  all twelve actual-ancestor affine coefficients; the common length-28
  constant and the two literal words with even costs 18 and 16; eight CRT
  sources with binary valuations from 23 through 103. Every one of their
  twelve actual ancestors exceeds its unchanged original, while the second
  word pays one quarter of that original. The uniform lower-bound arithmetic
  is checked exactly; the infinite family still uses the algebraic proof.
* **Overflow:** both alternatives in each of the two noninterval support
  fibers are replayed to the first failed inverse odd operation. The exact
  residual inequality, legal literal suffix and resulting canonical payer
  are checked. A separate case covers equality between the odd-count saving
  and the initial reserve. The overflow examples also forward-descend; they
  validate a decoder, not universal coverage.
* **Endpoint cone:** thirteen retained meeting words are checked directly,
  including both specified changed-odd-unit examples. Every cone numerator,
  valuation and canonical payer is recomputed. The asset is a collection of
  literal witnesses, not a cached success log. It was selected by finite
  simultaneous forward orbit search. The checker validates the meetings;
  it does not claim that their clocks or payers are minimal. Exact phase
  witnesses at ranks 2, 4, 8 and 44 check the pure-half coverage obstruction.
* **Finite clocks:** for each horizon 1 through 10, all its prefixes and all
  competing words at each prefix are checked. Every native endpoint candidate
  is replayed literally and fails to be strictly smaller than its original.
  This is finite evidence for the separately proved uniform finite-clock
  obstruction, not an obstruction to variable-length search.
* **Controls:** the native 3x-1 cycles through 5 and 17 and the native 5x+1
  cycles through 13 and 17 are regenerated. The two long words' constants
  for multiplier five are recomputed. Equal-constant algebra alone does not
  separate the sign; no coverage theorem for either control is presumed.

## Bounds and limitations

Each orbit or parent trace has a 10000-step ceiling and fails if that ceiling
is exhausted. Each queried backward constant fiber has a 250000-state ceiling
and fails if it is exhausted. Cached subproblem values are local to the current
run and are never accepted as a retained result. They only avoid repeated
arithmetic. No long alternating-word census or unbounded search is needed by
this entry point.

These checks do not prove eventual guarded coverage, a Collatz solution or a
strictly weaker keystone. They validate the displayed finite witnesses and
algebraic decoders. The implication from an exhaustive finite avoidance
certificate to an all-budget exclusion, and every other infinite implication,
must be read in the owning mathematical arguments.
