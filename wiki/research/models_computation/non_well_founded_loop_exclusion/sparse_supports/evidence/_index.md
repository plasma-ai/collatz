---
name: research/models_computation/non_well_founded_loop_exclusion/sparse_supports/evidence
desc: "Complete Boolean support census, 296 finite automaton implications, and six exact carry reductions."
tags: []
sources: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:25:21Z
---

# research/models_computation/non_well_founded_loop_exclusion/sparse_supports/evidence

[[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/_index|..]]

[[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/evidence/main.py|main.py]]: ...

[[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/evidence/produce.py|produce.py]]: ...

***

`main.py` checks every finite obligation described by the
[[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/_index|owning research page]].
The exact domains are in `util/`; `assets/support_frontier.json` holds
all surviving supports, carry triples, rectangular words and partitions.
The full census is reconstructed and compared with this retained data.
Other reconstructed data go to ignored `output/`. No success log is
used as a premise.

The optional `produce.py` tests twelve nonlinear coefficient systems.
Its SAT, UNSAT or UNKNOWN reports are discovery output; it awards no
verification standing and is not part of the default evidence check.
