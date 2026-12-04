---
name: research/g0_cycles/normalized_quotient_coupling/evidence
desc: "Exact input words and optimized replay of the finite coupling witnesses; all analytic and ordinary-selector limitations are explicit."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/normalized_quotient_coupling/evidence

[[research/g0_cycles/normalized_quotient_coupling/_index|..]]

[[research/g0_cycles/normalized_quotient_coupling/evidence/main.py|main.py]]: ...

***

Run the full check from the repository environment:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/normalized_quotient_coupling/evidence/main.py
```

Expected runtime is a few minutes on one CPU, with memory below 2 GiB.
Dependencies are the Python standard library and the repository's `tools`
checker. Arithmetic is exact integers and `Fraction`, with no numerical
tolerances. Inputs resolve relative to the script. A failed obligation raises
or returns nonzero, including under optimization. `--quick` explicitly omits
the large covers, bounded raw-packet search and thin finite remainders; it is
not a full verification of those clauses. The default executes all of them.

## Checked clauses

* Exact rational constants in the three conditional ordinary relation cutoffs.
  The imported logarithm estimate and the infinite combinatorial argument
  are mathematical premises/proofs, not checked by this computation.
* The complete ordinary orbit from 1789722051, its four paid rows, relation,
  count balance, carry -810 and stripped value 5, with its nonbinary exits.
  Local zero/base witnesses from the paths through 27 and 15 are also checked.
* Full native source reconstruction, literal valuation, closing seam and
  quotient recurrence for every retained source word used in a check.
* The K40 relation, its exact dual denominator, failed transport, delayed
  family samples, all distinct normalized subset packets on the stated
  sources, carry repairs, high-minimum K1224 source and all-zero carry case.
* The literal four-way ten-row compressed target and every averaging division.
* Signed 3x-1, negative 3x+1 and multiplier-five controls at their exact
  literal words, and the closed modulo-five concentration source.
* Complete pair covers below 48c on the retained K15601 counterexample,
  its unique residue-bearing pair, the minimum over all two-quotient sums,
  and one explicit balanced-triple repair. No global triple minimum is claimed.
* The separate K40 rational-weight packet test, allowing repeated constituents,
  at least two distinct ones, and common denominators two through four.
  All 40 eligible supports give 18 states, five internal edges and no cycle.
* Complete pair minima on the three initial words; brute-force agreement
  of the threshold cover on the two 306-row words; the literal exponent-two
  near-return of the original K15601 minimum. On `graph306` the initial
  pair abs(u_32-u_34)/24<c is also checked directly.
* All sixteen ordered-depth-pair ranges on the K11611 fixture; all 13419
  balanced positive cells K<256 and 54038 two-run positive cells K<512;
  the K40 raw-phase packet graph with sizes two through five.

These checks are author evidence, not independent review. None establishes
the closed ordinary selector or exclusion of arbitrary binary cycles.

## Inputs and provenance

The exact exponent words are in `assets/words.json`; no huge phase array or
cached success output is an input. Each phase is reconstructed from its
word's affine content and determinant. The three keys `graph306`,
`cross306`, `original15601` retain explicit initial native test sources.
`pair15601` is a neighboring word found by swaps in the last of these and
used as an exact counterexample; the discovery search is not needed to
check it. `relation40` is the four-block content parallelogram specified
in the transport account. `tall1224` prepends the stated common mechanical
prefix. The five `grid` inputs use independent binary switches with a
long two-run and a final one-run. `content_blocks` are the four explicit
ten-row blocks of the successful content average.

The `depth11611` input is obtained from a cyclic depth word with 291
additional ones and Euler circuits containing 283 copies of every ordered
pair on {1,2,3,4}, split into the rising set 11,12,21,13,31,22 and its
complement. The exact retained word, rather than a shuffle seed, is the
certificate: replay checks the cell, primitivity, all pair counts and all
range inequalities. No probabilistic assertion uses its discovery.

## Complete covering arguments

For a difference minimizer with exact valuations (a,b), consider its
sorted class modulo 2^a3^b. An intervening distinct value would give a
smaller raw gap with at least the same paid divisibility and hence a
smaller stripped difference. It is enough to inspect adjacent pairs in
every class at every non-singleton level. This proves `pair_min` complete.

A minimum alone is insufficient for the joint selector. `small_pairs`
instead inspects every raw gap below 48c*2^a3^b in each class and retains
only exact-valuation pairs. Every relevant pair occurs at its unique
valuation level; every reported value is recomputed from the source.

For the sum minimum, apply the same covering argument to the colored
values {u_i} and {-u_j}. Between two opposite-color endpoints any
intervening value gives a smaller opposite-color gap to one endpoint,
with at least the same divisibility. Equal values retain their available
colors. Thus adjacent opposite-color gaps across every residue class
cover the nonzero minimum. It includes repeated original indices.

The packet tests enumerate all distinct subsets of size at least two
inside each declared current/following depth class, filter by integrality,
residue and exact valuation, and join equal admitted states. The complete
normalized graphs carry a decreasing exit rank. The separate raw-phase
graph is complete only for packet sizes two through five. These are
different finite domains and neither excludes all weighted averages.
The rational-weight test uses all multisets of sizes two through four
inside each depth-pair class, excluding singleton supports; it is complete
only for that bounded denominator domain.

## Verification limits

The shared replay supports the finite witnesses used by L12664 and L12665
and the finite construction tests around L12662, L12663 and L12666-L12668.
Their infinite implications are proved on their claim pages; no success
banner proves a missing supplier. The complete threshold cover and finite
remainders were run with Python optimization enabled. The signed controls
survive. All claim standing remains author-recorded.

`util/README.md` describes the files in `util/`.
