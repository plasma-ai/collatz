---
name: theory/models_computation/L10965_period_three_ancestor_boundary/evidence
title: "L10965 exact finite evidence"
desc: "Replay command, exact finite inputs, coverage and limitations."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# L10965 exact finite evidence

[[theory/models_computation/L10965_period_three_ancestor_boundary/_index|..]]

[[theory/models_computation/L10965_period_three_ancestor_boundary/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L10965_period_three_ancestor_boundary/evidence/main.py
```

`--quick` has the same finite scope. No solver, Lean build or network is used.
Generated reports go only to ignored `output/`. All validation predicates
are explicit exceptions and remain active under `python -O`.

Observed full replay, including `python -O`: `ALL CHECKS PASS (3 checks)`.
The three groups together took less than one second. Each group contains
the complete enumeration or optimization described below.

The replay runs three dependent finite checks, in order. The center census
enumerates all 28 distinct 3-adic unit rationals -a/(2^p-1) in [-1,0), p<=6,
and all contracting unit paths through depth 16, without a valuation cap.
The pruning criterion is a necessary total-cost bound even after optimistic
valuation-one completion. It recomputes the retained center outcomes and
replays every contracting witness.

The product check constructs the 14 complete components, totaling 68 states,
enumerates all 4096 width-12 products, and checks 148 rigid words and all
required period-at-most-three words. It replays every depth-four path with
valuations at most four on the twelve specified ordinary sources R=18,20,22
and four guarded m near 90,180,360,720. This valuation bound belongs only to
the density samples, not to the separate depth-16 contraction census.

The adaptive search minimizes total valuation at depth R+4 on the eight
specified ordinary sources R=2,4,...,16 and guarded m near 120. It uses an
initial upper bound of four per edge and memoizes (used depth, current
residue modulo 3^(remaining depth+1)), retaining the smaller total cost.
That residue determines all remaining integral/unit choices. Every reported
path is replayed on its actual positive source and compared with the retained
witness, minimum cost, endpoint and width-12 density. The minimized quantity
is total valuation, not binary length.

`assets/center_results.json` records exact bounded census outcomes and
contracting witnesses. `assets/adaptive_witnesses.json` records the eight
ordinary sources and their minimizing paths. Neither is treated as a cached
successful run: the program recomputes the search and checks the paths.
The generated `output/period_three_boundary.json` supplies the rigidity table
to the adaptive replay; the entry point always regenerates it first.

No search proves a uniform bound as R or m grows. The finite-depth ordinary
consequence also uses the explicit affine estimate in the proof. These
sources have not been shown compatible with every payer-maximality condition.


The evidence is author work and awards no independent verification tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
