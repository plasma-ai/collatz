---
name: research/g0_cycles/nonaffine_words/residue_transducer/evidence
desc: "Exact replay of residue and dual certificates, canonical parameters, primitive-rank failures and full signed-drift cells."
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:49:13Z
---

# research/g0_cycles/nonaffine_words/residue_transducer/evidence

[[research/g0_cycles/nonaffine_words/residue_transducer/_index|..]]

[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/main.py|main.py]]: ...

[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_transducer/evidence/main.py
```

This author checker uses standard-library integer and Fraction arithmetic
and the repository Checker. It normally takes seconds. Every obligation
fails nonzero even under Python -O. The evidence supports the finite
witnesses and algebra in
[[research/g0_cycles/nonaffine_words/residue_transducer/_index|the residue construction]],
[[research/g0_cycles/nonaffine_words/residue_transducer/graph_failures|the rank and order failures]],
[[research/g0_cycles/nonaffine_words/residue_transducer/arithmetic_limits|the arithmetic restrictions]],
and [[research/g0_cycles/nonaffine_words/residue_transducer/dual_clock|the dual consumer]].
It confers no independent verification tier and proves no uniform supplier.

## Exact inputs and checked scope

- `assets/residue.json` contains six accepted source-only search outputs.
  Each includes source and target words, all phase values, parameters,
  defects and both clocks. The checker verifies every edge, forward
  and inverse row, positivity, exact valuations, full prime-power
  cancellation and original primitive rank.
- `assets/canonical.json` contains their canonical representations, an
  actual forcing-five integer pair, and rational and integer versions
  of the period-six to period-three maximum-increase control. Every
  target rotation is also normalized and checked. A one-state mutation
  of each of these fifteen certificates must fail.
- `assets/integer_graph.json` contains five more decreasing integer
  graph certificates and the deterministic two-lap counterexample.
- `assets/drift.json` records exact branch inputs and expected counts
  for nine cells: unit (8,13), (15,24), (17,27); multiplier-five (3,7);
  minus (2,3), (7,11); and forcing 295 at (6,10), thirteen at (15,24),
  five at (17,27). The default run enumerates each entire upper section
  anew and compares drift signs, extrema and every integer fixed input.
  The counts in this asset are expectations, never cached success evidence.
- `assets/dual.json` contains three complete positive convolution
  certificates. The checker recomputes full-modulus identities and
  exact finite crossing sums, including integer lifts spanning periods.

The driver also checks actual ordinary unit order and contraction
counterexamples, 12318 dyadic clock identities, the local-matrix
counterexample, both changed-count denominator controls, the residue
lookup and five digit families on the six named forcing-five cycles.
`--quick` omits only complete drift-cell enumeration; it still checks
every retained certificate and fixed input.

## Reproducing discovery

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_transducer/evidence/produce.py
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_transducer/evidence/produce.py --mode normalization
```

The default source-only search takes words, m,d,p,q and a finite radius,
never a target word. It reproduces all six inputs and tests the empty
period-17 box at radius 482. Its strict-maximum filter is sufficient
for its primitive source inputs, but is deliberately not described as
complete for lexicographic rank: proper roots with larger maxima exist.

The normalization mode checks every rooted word in positive cells
2<=K<=8, K<A<2K, then every ordered pair of necklace representatives
whose target denominator divides the source denominator: 7835 words
and 249891 pairs. It is slower, normally minutes. This is a finite
check of the formulas, not an extrapolated coverage claim.

Both modes write proposals only to ignored `output/`, or to an explicit
`--outdir`. Saved proposals become evidence only after the separate
retained-input checker accepts their complete rows. No local scratch
path, external paper, network input or compiled Lean artifact is needed.
