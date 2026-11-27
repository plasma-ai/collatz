---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence
desc: Exact executable checks of all-cut prices, phase-compatible bursts and complete finite exceptional-cut covers.
tags: []
sources: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:14:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence/main.py
```

The default runs the finite domains in [the mathematical account](../finite_controls.md),
the actual burst checks K=6,...,18 and modular lifts K=32,64,128,256,
coupled words with 1,2,3,4,8,16 edges, fresh-source tests at endpoints 8,16,32,
and the departure and bounded-cycle-beam probes. Allow a few minutes on one
core. `--quick` omits only the last two discovery probes. Both modes fully
check the two complete finite exceptional-cut exclusions and the seed-seven
and unit controls. `python -O` retains all arithmetic guards.

Dependencies are the repository Python environment, the existing joint-clock
chain realizer, L328's rational logarithm enclosure, and the retained source-one
path, cycle inputs and alignment witnesses in the adjacent evidence owners.
No private state, network or machine-local path is read. Inputs in
`assets/seeded.json` and `assets/seeded_floor.json` are complete selected finite
paths, retained from bounded beams: the checker replays their equations,
unit conditions, totals, endpoint and, for the latter, every floor. Floating
scores are diagnostic and never certify inequalities. `util/probes.py` retains
the optional deterministic search mechanism; cached outputs certify nothing.

All decisions use integers or Fraction except heuristic ordering and reported
logarithms. Disposable output stays in `output/`. The shared Checker propagates
every failed obligation, including under optimization. These are author checks,
not an independent tier, cofinal selector or exclusion of an infinite orbit.
