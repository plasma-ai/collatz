---
name: research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence
desc: "Exact replay contract for the signed carry language, norm witnesses, and bounded native controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence

[[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|..]]

[[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py
```

The entry point uses the standard library, SymPy and `tools.Checker`.
Full and `--quick` perform identical checks. Runtime is normally a few
seconds. Every obligation remains active under optimized Python. No network,
private paths, search logs or cached success are inputs. Fresh reports go
only to ignored `output/`.

`assets/carry_sources.json` contains 530 exact source words with their
multipliers, forcings and native conductors. They are a finite test bank,
not a complete census or a certification of class leastness. The checker
reconstructs every original primitive cycle and every admitted target. It
enumerates all paths in the two specified finite state sets through the
source's full period; this is complete only for those coefficients and
those inputs. The 106- and 414-state boxes yield 73 and 123 nonconstant
targets. Selection of the first accepted path can change its cyclic anchor;
its complete literal target and primitive rank are checked independently.

`assets/return_witnesses.json` contains three source words, their quadratic
phase labels, transient valuation lists and full target cycles. These are
mathematical witnesses extracted from finite searches. Replay reconstructs
them from fixed-point equations and actual iterations, validates the entire
conductor and proves the displayed first-return lengths and rank decreases.
`assets/eight_swaps.json` gives counts, eight positions and an expected exact
norm. The word and resultant are recomputed, not trusted from a saved banner.

The entry point also checks all 2541 single-block parameter triples in
0<=u,v<=10 and 0<=w<=20, including 786 positive determinants and 261
maximum failures outside the sufficient w>=4 guard. It tests 1000 specified
pseudorandom concatenations (840 positive primitive sources), the two-block
actual-half example, and single/20-block examples at counts (1637,2595).
Those large examples have full nonunit conductor and both normalized minima
above 3; no ordinary status is inferred from their size. Both half factors
are tested on the actual-half example and fail full cancellation there.

For auxiliary results, replay covers 25299 complete positive-composition
comparisons for balanced maximum minimality and carry decoding, 561 exact
trinomial norms, 734 one/two-swap norms, and the conditional tail's two
integer inequalities. The conductor-13 exclusion uses all 131 positive
compositions in its complete K<=5 slope domain. The eight-swap counterexample
uses an exact integer resultant. General extremum, norm and transducer
arguments are on their claim pages; these finite checks do not replace them.

The nonlinear controls replay all direct quadratic seeds on the named
conductor-13 and conductor-29 sources and retain finite caps on the large-prime
source. Mixed-power checks enumerate the stated exponent rectangle and all
76 cancelling representations, then replay all 17 integer seeds to 1.
They certify only the declared bounds. The earlier failed inverse and
mechanical projections retain their existing evidence homes.
