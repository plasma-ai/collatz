---
name: theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/evidence
desc: "Solver-free exact replay of four universal covariance identities, a fixed PSD face reduction and arithmetic scope controls."
tags: []
sources: []
created: 2026-10-28T04:59:07Z
updated: 2026-10-28T04:59:07Z
---

# theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/evidence/main.py|main.py]]: ...

***

This evidence is author-recorded. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/evidence/main.py
```

The entry point uses exact integer and rational arithmetic and the shared
Checker. It reads only retained inputs, writes no success artifacts and
returns a nonzero exit on any failed obligation, including under Python
optimization. No optimization package is needed for replay.

`assets/covariance_weights.json` holds four positive rational lists with
supports 335,324,293,282. The checker decodes every source and native target
from its actual leading one, retains all alternating operator words, and
checks every Gram entry and length balance after clearing denominators.
The only algebra reductions are PP=P and NNNN=0. Literal readout-kernel
substitutions follow the proof's order and are tested against unintended
propagation to descendants.

`assets/fixed_projection_faces.json` retains a separate initialized
five-coordinate model and its exact native face certificates. Each face
identity is replayed before the corresponding coordinate rows are removed.
The final 3->5 contradiction and the invariant fifth coordinate are checked.

The driver also checks the odd binomial expansion, actual all-ones finite
segments, the distinct arithmetic control balances and an exact
size-five counterexample to reusing the first list. Those finite checks
do not independently establish the written infinite all-ones consumer or
the formal evaluation into arbitrary real vector spaces.

The weights were discovered by a sparse nonnegative linear program,
pruning only columns forced zero by homogeneous rows of one sign, followed
by exact rational recovery. Their replay uses neither pruning nor solver
status.
