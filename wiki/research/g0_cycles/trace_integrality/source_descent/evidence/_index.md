---
name: research/g0_cycles/trace_integrality/source_descent/evidence
desc: "Exact integer and rational evidence for L2636-L2639, the named controls and corrected finite comparison populations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:24:14Z
---

# research/g0_cycles/trace_integrality/source_descent/evidence

[[research/g0_cycles/trace_integrality/source_descent/_index|..]]

[[research/g0_cycles/trace_integrality/source_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_descent/evidence/main.py
```

The entry point defaults to the complete declared finite check and uses
the shared Checker and evidence_parser. Every mathematical obligation
is active under optimized Python; failures exit nonzero. Dependencies
are Python's standard library and the repository tools package. Runtime
is normally under a few minutes, with memory well below four GiB.

The [[research/g0_cycles/trace_integrality/source_descent/finite_tests|mathematical
owner]] states every domain and coverage qualification. The checker
recomputes the 3506 primitive small-source representatives, their
canonical heights and smoothing trajectories, all interior rotation
lattice words, all named proper-window closing bounds, complete literal
graphs below the stated maxima, and the descriptive comparison counts.
The proof pages of L2636-L2639 carry the uniform arguments; these finite
calculations do not prove ordinary-source target existence.

Exact inputs live in `assets/finite_counts.json`, `assets/baseline.json`
and `assets/swaps.json`; these retain expected finite aggregates that
must match fresh calculations. The five earlier source words remain
in `wiki/research/g0_cycles/trace_integrality/evidence/assets/ranks.json`,
resolved relative to this owner. The other eight named words and the
coprime obstruction (31,31,1^75) are explicit in the code. Every source
is reconstructed by the carry formula and checked against its literal
rows; no cached success or scratch file is consumed. The source values
are exact integers, and all target calculations use exact fractions.

For the 191,251,277 controls the entire finite graph below the source
maximum completes the height test, even when direct box enumeration
is impractical. For the period-18 source beyond the graph cap, direct
enumeration completes the height family. The entry point checks that
no control is omitted by switching methods. Original rank, signs,
nonfixed targets and the larger-maximum period descent are preserved.

This is author evidence, not independent verification. No review or
Lean tier is inferred from its success.
