---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence
desc: "Portable exact replay of complete block kernels, changed head phases, modular parity prices and source-law controls."
created: 2026-10-29T20:50:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/main.py|main.py]]: ...

***

This entry checks the finite clauses of
[[theory/g1_tower/L12234_complete_block_contact_transition/_index|L12234, whole-block reconstruction]],
[[theory/g1_tower/L12235_coefficient_fiber_cap_recursion/_index|L12235, complete cap recursion]],
[[theory/g1_tower/L12236_strengthened_head_boundary/_index|L12236, changed head fibers]],
[[theory/g1_tower/L12237_modular_value_dual_price/_index|L12237, modular value phases and C63 price jump]],
[[theory/g1_tower/L12238_reset_contact_minimum/_index|L12238, both reset-family minima]], and
[[theory/g1_tower/L12239_fixed_positive_value_series/_index|L12239, the fixed positive nonliteral model]].
It also replays the exact failures and auxiliary controls in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/repairs|the repair analysis]].

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/main.py
```

The same command with `python -O` retains all obligations. It normally
finishes within two minutes. Arithmetic is integer or exact rational,
using the repository environment, python-flint and the shared Checker.
No external data, private files, cached PASS output or Lean is required.
The input domain is the declared literal sources, caps and orders in
`main.py`, together with the exact witness coordinates in
`assets/inputs.json`. Finite computations do not infer an H1 theorem.

The kernel routine checks the HNF transformation and its unimodularity,
nullity and every row equation. Image splitting retains integer lifts;
odd saturation is computed only after finding the full integral image.
The frame comparison imports the existing sibling evidence helpers by
path under this same retained research owner, without copying or changing
their recurrence. All new routines and witnesses resolve relative to
this evidence folder in an ordinary clone.

The C63 lower bound checks a single rational dual witness against the
whole outgoing kernel and an explicit incoming primal witness. Exact
squared inequalities prove the eleven-bit minimum jump. No floating
logarithm or incomplete enumeration certifies that comparison.
The reset family's general minimum follows from the displayed degree
forcing argument; the program checks its finite HNF inputs and six actual
starts. The fixed-$C$ model is expressly nonliteral.

Seven groups report success. A failed obligation gives a nonzero exit,
including under optimization. Repository lint does not execute or certify
these mathematical checks.

`assets/README.md` and `util/README.md` describe the files in those
folders.
