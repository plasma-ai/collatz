---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence
desc: Portable exact checks for the complete-word partition and joint-center formulas, with finite scope and both center heights retained.
tags: []
sources: []
created: 2026-10-28T19:46:33Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence/main.py

Add --quick to omit the full partition census, critical-clock search and both large center families. Quick mode still checks complete-word transport, recoloring, compatible content, packing, named joint witnesses, three-group partitions and signed/smooth controls. Full mode also runs every finite search in the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/finite_controls|declared domains]]. Python integers and Fraction decide identities, divisibility and price inequalities; floating logarithms only describe magnitudes and the explicitly heuristic greedy score. No optional external package or private path is needed beyond the repository's tools.Checker harness.

The complete run is expected to take about ten minutes on one core. Each check reports failure through an optimization-safe guard and the entry point exits nonzero on any failed obligation, including under python -O. Generated tables go only to the ignored output directory. Required exact witness inputs are in assets/joint_witnesses.json; the other inputs are the deterministic word and CRT constructions documented on the control page. No cached success output is used.

The written proofs of L3814-L3816 establish their general statements. These computations check finite formulas and counterexamples only; they give no cofinal existence, no infinite H1 realization and no independent verification tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
