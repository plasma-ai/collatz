---
name: theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/evidence
desc: "Exact finite interfaces and retained mathematical inputs; asymptotic proofs remain author-recorded."
tags: []
sources: []
created: 2026-10-27T11:55:11Z
updated: 2026-10-27T12:00:59Z
---

# theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/evidence

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/evidence/main.py|main.py]]: ...

***

## Reproduction and scope

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/evidence/main.py`.
The same command with `python -O` runs every obligation with optimization;
no theorem check uses a bare assert. Python and the repository's shared
Checker are required. Default execution is the full stated finite check,
run sequentially. Allow several minutes on a slow machine.

Nine sparse systems (seven deterministic generated systems and two
retained rational supports after exact scaling) are tested on every binary
word through length twelve, every split, and the readout and full dependency
sets. Both dependency inequalities are checked. Fifteen labelled de Bruijn
cycles of orders 4, 8, and 12 test five automata including a periodic clock.
Their exact checks concern path closure, stationarity and block marginals;
floating entropy summaries are diagnostic only. The balanced periodic word
01 is a counterexample to using one-bit balance as the premise.

The entry point creates a fresh temporary directory under ignored
`evidence/output/`, or the explicit `--outdir`, for every run. Helpers are
sequenced so a downstream check reads newly recomputed data. Every failed
obligation propagates a nonzero exit. Success does not award independent
verification or prove the infinite argument.
