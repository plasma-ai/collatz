---
name: theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence
desc: "Exact four-state recurrence, actual comparison rows, and rational replay of sparse finite fits and counterexamples."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence

[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence/main.py|main.py]]: ...

[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence/produce.py|produce.py]]: ...

[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence/sparse_produce.py|sparse_produce.py]]: ...

***

Run `main.py` from the repository root with the project Python environment. It checks exact finite identities and witnesses without an optimizer. The universal claims have prose proofs; these tests do not establish their asymptotic assertions.

The full deterministic check takes a few seconds and has no reduced quick
mode. It uses Python integers and rational arithmetic, resolves inputs from
the checker's location, and reports failed obligations under `python -O`.


## Sparse necessary formulas and failed fits

`assets/sparse_cases.json` defines 30 exact unbounded-real necessary formulas;
`assets/sparse_models.json` retains 22 rational finite fits and their failed
actual odd edges. These are mathematical inputs extracted from synthesis,
with elapsed times and solver transcripts omitted. The checker recomputes
every imposed inequality, each failure and its four actual companion rows,
and each retained positive-cycle potential. It does not run the solver or
validate an UNSAT proof. The finite formulas' unresolved and solver-only
standing is stated in the counter construction page.

`sparse_produce.py` is optional discovery, requiring the repository's Z3
dependency. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence/sparse_produce.py --case weak_growth_genuine_min_three --seconds 45`.
Its default is the unresolved 49-comparison, three-counter, weak-zero case
with a genuine minimum and a positive one-digit cycle region. No weight or
initial-counter magnitude box is imposed. `--list` prints the other exact
cases. Output goes only to ignored `output/` or an explicit destination.
Timeout is not infeasibility, and SAT is only a necessary finite fit.
