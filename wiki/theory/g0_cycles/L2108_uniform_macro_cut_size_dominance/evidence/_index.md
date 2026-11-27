---
name: theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/evidence
desc: "Exact rational logarithm enclosures verify a compressed primitive rational counterword without expanding its enormous period."
tags: []
sources: []
created: 2026-10-26T09:26:58Z
updated: 2026-10-26T09:26:58Z
---

# theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/evidence

[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_index|..]]

[[theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/evidence/main.py`.
The shared helper and compressed input `assets/bounded_run_counterword.json`
are retained in the coupled-excursion research evidence. They use exact
integer and rational arithmetic, with 180 terms of two convergent logarithm
series and proved rational remainder bounds. Every failed check returns
nonzero through `tools.Checker`, including under optimized Python.

The program checks both finite macro tables, the coefficient identities,
the explicit k and ell, odd macro count, and all inequalities needed for
the lower bound on every seed value. The word is specified by two repetition
counts; materializing it is unnecessary. The primitive-word and every-cut
arguments are the prose proof. The program runs in seconds, uses no external
logarithm oracle, and does not establish ordinary source integrality.
