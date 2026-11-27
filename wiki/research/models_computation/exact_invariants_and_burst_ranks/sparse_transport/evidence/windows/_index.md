---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows
title: "Window selection and unchanged-source evidence"
desc: "Exact relative bases, carries, residues, source replays and arithmetic counterexamples."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:00:37Z
---

# Window selection and unchanged-source evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/main.py|main.py]]: ...

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/produce.py|produce.py]]: ...

***

Run `main.py` from the repository root. Its docstring specifies the finite
domain and dependencies. The default and `--quick` modes check the same
domain, with exact integers, rational intervals and active `Checker`
predicates. The predicates also run under optimized Python. Successful
cached output supplies no warrant.

The required JSON assets contain coefficient matrices, finite words, exact
originals and companions, and control witnesses. The driver reconstructs
the complete originals using the adjacent arithmetic source decoder: it
retains clocks 81 and 86, companion clock 78, Q clock 23, source R, all
internal Q edges, and mass 4/R^2. The four monic, carry and residue panels
use the same four originals. A fifth original checks the periodic source
bound. All source-adjusted margins remain nonpositive.

`produce.py --width 16` reconstructs exploratory relative bases and carry
candidates for four binary words. It writes only disposable `output/`
files. Selection is separate from `main.py`, which verifies retained
identities and reconstructs the full integral kernels without trusting
a chosen LLL basis or a cached verdict. The selectors are finite tools,
not implementations of an unproved uniform estimate.

The written arguments establish the arbitrary-width identities and
counterexamples. The field computations check degrees 2 through 7; the
native large-boundary extension is proved symbolically. The finite
persistent-carry checks supplement an exact infinite recurrence proof.
The same-constant enlarged-alphabet control pays its correct digit-height
bound. Native 3x-1 and 5x+1 cycles retain quadratic occupation energy,
and the injective ray retains linear energy.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The research sketch separates these checks from the open all-height selector and full positive exit estimate]].
