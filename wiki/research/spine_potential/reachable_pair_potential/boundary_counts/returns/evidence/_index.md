---
name: research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence
desc: "Recomputable exact return prices, buffered record cuts, original-source residuals and large-integer mixed-word counterexamples."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:04:13Z
---

# research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence

[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/_index|..]]

[[research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/main.py|main.py]]: ...

***

This evidence supports the finite identities and examples in L7847-L7848.
L7849 is an elementary argument and needs no numerical reduction.
From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/boundary_counts/returns/evidence/main.py
```

The default computes all dyadic first-return graphs N=2^1,...,2^20,
macro graphs at N=32,4096,65536,1048576, all twelve exact rational-price
cases N=32,64,128 and H=2,4,16,64, six power-of-two endpoint families,
and the mixed-word and cycle controls. Allow a few minutes and less than
4 GiB. The optional `--quick` reduces the step graphs to N<=4096 and
macro graphs to N=32,4096; all rational cases and integer families remain.

`util/return_graph.py` retains exact roots, integer component counts and
prefix fractions. Its full floating weight fields are diagnostics only and
are not used to decide a check. `util/exact_flow.py` compares graph prices
against independently flattened original-source paths and independently
computes the pre-exit record charges. `util/maximal_runs.py` compares every
root at N=32,4096 against ordinary step iteration, keeps unresolved rows
explicit at a macro cutoff, and constructs sources as large as 22136 bits.
All obligations survive `python -O`; a failed check gives nonzero exit.
No cached output, private path, external data, infinite-tail bound or
universal convergence assertion is required by or certified by this run.
