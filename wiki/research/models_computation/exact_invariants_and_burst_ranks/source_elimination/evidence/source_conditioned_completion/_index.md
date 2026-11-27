---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_conditioned_completion
title: "Evidence for source-conditioned completion"
desc: "Exact ordinary charge, numerical merger, nonzero-root and lifted-delay fixtures, with complete control cycles."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:24:41Z
---

# Evidence for source-conditioned completion

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_conditioned_completion/main.py|main.py]]: ...

***

This entry point supports the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_conditioned_completion|source-conditioned completion argument]].
It completely replays the ordinary charge range 1..27, three unequal-clock
mergers and two common-clock numerical roots with nonzero affine defect.
It checks the four lifted packet parameters h=16,64,256,1024, their exact
four-O initial run and absence of fixed-k=1 affine absorption through h
letters. It also replays the complete 3x-1 cycles through 5 and 17 and
5x+1 cycles through 13 and 17, and the full R4 orbit.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_conditioned_completion/main.py
```

Runtime is below one second. Inputs are the explicit witnesses in
`assets/ordinary_interfaces.json`; the program recomputes every word,
residue and defect from its seed. All arithmetic is exact and an exhausted
iteration bound fails explicitly, including with Python optimization enabled.
The entry point writes nothing. Finite delay checks do not prove an infinite
delay theorem, a native selector or a convergence theorem. No independent
verification tier is claimed.
