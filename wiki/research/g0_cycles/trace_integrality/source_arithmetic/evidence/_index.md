---
name: research/g0_cycles/trace_integrality/source_arithmetic/evidence
desc: "Self-contained exact evidence for L2640-L2643, their finite reductions, complete source controls and corrected counterexamples."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:18:24Z
---

# research/g0_cycles/trace_integrality/source_arithmetic/evidence

[[research/g0_cycles/trace_integrality/source_arithmetic/_index|..]]

[[research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py
```

The default is the complete declared check; no quick mode is supplied.
It uses tools.Checker and evidence_parser, so every obligation remains
active under optimized Python and failure exits nonzero. Arithmetic is
exact Python integers and fractions, with SymPy for full divisors and
multiplicative orders. Runtime is under a few minutes and memory is
below four GiB. No dependency installation is needed in the prepared
repository environment.

The [[research/g0_cycles/trace_integrality/source_arithmetic/finite_tests|mathematical
owner]] specifies the domains and coverage. Helpers in util/ contain
the gap graph, convergence floor, exact cutoff, complete mixed-forcing
enumeration and direct original composition, state residual orders,
fixed-forcing first test, determinant localization, height images and
all-phase window extension. The source words are reconstructed by
literal carry arithmetic. Five words are read by repository-relative
path from the existing
`wiki/research/g0_cycles/trace_integrality/evidence/assets/ranks.json`;
the other eight are explicit in util/controls.py. Negative ordinary
mirrors are checked explicitly.

The adjacent assets/finite_counts.json holds exact finite aggregate
expectations and the thirteen complete window-interval traces. Every
quantity is freshly recomputed and compared; the file is not a cached
success receipt. The checker imports no disposable data and does not
use hashes, machine-local paths, floating logarithms or prior success
output. L2640-L2643 carry the unbounded mathematical reductions;
the evidence does not certify Rhin's published proof or prove the
unrestricted ordinary target supplier.

This is author evidence only. No independent verification tier is
inferred from its success.
