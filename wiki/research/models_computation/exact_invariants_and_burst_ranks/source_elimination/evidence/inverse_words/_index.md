---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words
desc: "Exact finite word, affine-family and scoped-obstruction evidence for L5264-L5267."
tags: []
sources: []
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:52:52Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_words/main.py

The deterministic entry point uses Python integer and Fraction arithmetic
and tools.Checker. Its only non-code input is assets/cases.json, holding
the exact words, bases and increments found by finite word searches and
then checked as witnesses. No discovery search or cached success is a
premise. Every failed obligation exits nonzero, including under python -O.

The full check tests relaxed normalization on all legal words with one to
three macros, exponents 1 through 8 and meetings 1 through 40; compares
all carry maxima through length 12 at four valuation layers; enumerates
all fixed-clock candidates for the 35 and 109766 meeting examples;
checks every affine prefix and intersection for both uniform families;
replays four fixed-precision constructions; resolves the complete
lower-rank canonical-source union for 123; and computes the resolved H
values for 27 and every smaller odd positive integer. Four recorded
local replacements and native control guards are also checked. A bounded
macro search is retained separately in util/bounded.py and is run by the
same entry point at depth four on its three named sources; any exhausted
cap is an error, not a negative answer.

These computations take seconds to tens of seconds, within 2 GiB. They
do not select a successful row at unbounded clock or odd depth. The
uniform families and all-M pruning obstruction rely on their written
finite reductions and algebra, not extrapolation from samples. Generated
diagnostic tables go only to ignored output/.
