---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic
title: "Mixed return and arithmetic supplier evidence"
desc: "Exact original-source decoding, repeated blocks, increasing-run Pade forms, balanced-pair bounds and counterexamples to generic extensions."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# Mixed return and arithmetic supplier evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py|main.py]]: ...

***

Run `main.py` from the repository root. Its module docstring states the complete finite domain, dependencies and runtime. Both the default and `--quick` mode run that domain. `assets/witnesses.json` holds the exact originals, companions, unpaid exits, parity obstruction and primitive cancellation witness. The driver reconstructs and compares them; cached output supplies no warrant.

The helpers use integer and rational arithmetic with active `Checker` predicates, including under optimized Python. SymPy supplies exact matrix and polynomial operations. The main program writes disposable results only below `output/`. The written proofs, rather than finite extrapolation, support the infinite statements.

The evidence retains literal source clocks 81 and 86, companion clock 78, Q boundary clock 23, original R and weight, and every internal Q edge in the replay domain. The native 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17 still have quadratic energy; an injective ray has linear energy. None of the restricted grammars covers those controls or all positive exits.
