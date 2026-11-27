---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport
desc: Exact native-word, original-price, terminal and finite-corridor checks with retained input guards and explicit finite limits.
tags: []
sources: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T04:59:08Z
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_transport/main.py|main.py]]: ...

***

This is author executable evidence for the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_transport|terminal transport argument]]
and its original pure-even and one-odd claim cards. Run `main.py` from the
repository root using `uv run --no-sync python` and this directory's path.
The standard library and `tools.Checker` are the only dependencies.
Full and optimized runs check the same twelve components; failures remain
nonzero under `python -O`. Typical runtime is under two minutes.

`assets/` retains exact mathematical witnesses and the complete bounded
waypoint input guards. Their provenance is exact integer/rational construction
and finite native replay, not an independent review. The default replays
the guards; `util/produce_power_chain.py` preserves their deterministic
discovery procedure separately. Disposable recomputations and component logs
go only to ignored `output/`. No private path or saved success is consumed.

`--only terminal_branches` runs the original terminal claim checks, with its
scope explicit. The default runs every required component. Finite nonmeeting
panels do not exclude all words, and the compact-state checks do not turn
existential cylinders into occurrence for a fixed original. The prose supplies
the unbounded inductions and the conditional whole-C consumer.
