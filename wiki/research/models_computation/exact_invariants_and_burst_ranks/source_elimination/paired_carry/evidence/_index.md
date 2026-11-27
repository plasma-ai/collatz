---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence
title: "Paired-carry exact evidence"
desc: "Portable exact checks of the native trace, residual and carry fixtures, controls, valuation families and finite original-price inverse banks."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# Paired-carry exact evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/main.py|main.py]]: ...

***

Run the complete exact check from the corpus root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/main.py
```

The program uses integer and rational arithmetic only. It resolves the
existing `center_witnesses.json` from the `exponent_clauses` evidence owner
under `wiki/`; all other inputs are the explicit finite domains and native
words in the code. No private paths, cached output, or external service are
required. The fixed exponent of the ordinary source is never expanded.
Results are written to ignored `output/results.json`. Every obligation
raises on failure, including under `python -O`.

The default reconstructs both finite entrance words, their exact lifted
coefficients and full clock offsets, then runs eight supplied decreasing
returns; 18 further returns through clocks 2048, ending at `(770,769)`;
absence of subsequent common-root collisions inside that finite rectangle;
the block-16 residual policy and its exact plateau; all-prefix cycle
intersection arithmetic for the specified controls and positive rational
cycles; native adaptive and valuation fixtures; the complete depth-16
synchronous carry panel; the stated paid-head families; the modular
original-bank repairs; and the two original-price inverse banks through
source depth 16 and inverse depth 16. Expected runtime is below one minute
and memory below 1 GiB.

This is author evidence, not independent verification. Finite family
fixtures do not establish universal admission or any unproved infinite
extension. The symbolic arguments remain in the mathematical owner. In
particular, the negative-cycle shadow examples obstruct only continuation
policies restricted to their supplied head: their full smaller-original
bank closes them immediately through the predecessor `6z+1`. Local source
decrease is distinct from paying an inherited earlier source price. The
remaining general acquisition statement and the Collatz conjecture remain
open.
