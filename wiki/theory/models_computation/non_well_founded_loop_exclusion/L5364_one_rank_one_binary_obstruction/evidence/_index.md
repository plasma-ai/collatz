---
name: theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/evidence
desc: "Exact rank-one and rank-two carry calibrations, geometric moments at three scales, and all four finite strict-step patterns."
tags: []
sources: []
created: 2026-10-27T01:12:24Z
updated: 2026-10-27T01:12:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/evidence/main.py|main.py]]: ...

***

`main.py` uses a rank-one reset with two zero columns and a rank-two
block-stochastic binary matrix, in both digit orders and at scales
1/2, 1 and 2. It checks the six exact carries and the geometric moment
identity on every binary word of length zero through eight.
It also replays the four finite segment families for K=1 through 16,
checking the reset suffix before each selected strict parity and
avoidance of multiples of 3.

Run from the repository root with
`uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/evidence/main.py`.
Only the standard library and the repository Checker are used.
The checks take a few seconds and have finite scope; they do not
replace the general proof on the owning claim page.
