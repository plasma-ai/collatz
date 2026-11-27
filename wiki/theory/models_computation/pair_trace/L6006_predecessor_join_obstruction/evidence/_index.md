---
name: theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/evidence
desc: "Complete finite-orbit certificates verify rigid and pre-descent join obstructions and control failures."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/evidence

[[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/evidence/main.py`.

The entry point computes the full finite orbits of every smaller start for each test, verifies the period-two tail certificate ruling out every rigid join for 27, and locates its first flexible intersection at time 59. It also tests 31, 47 and 251 and the nontrivial control basins. It uses exact Python integers and the shared tools harness, no external inputs or output files, and normally takes seconds. Every guard exhaustion is an error, including under Python optimization; no divergent orbit is inferred from a failed finite search.

Successful execution supplies author evidence and awards no independent tier.
