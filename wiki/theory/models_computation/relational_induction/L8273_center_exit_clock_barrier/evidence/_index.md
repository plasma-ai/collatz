---
name: theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/evidence
desc: "Exact retained checks for L8273, with infinite scope supplied by its proof."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/evidence

[[theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/_index|..]]

[[theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/evidence/main.py
```

The entry point dispatches the `center_bank` section of the
[[research/models_computation/relational_induction/original_price_clauses/evidence/_index|shared deterministic evidence suite]],
whose specification defines inputs, limits and mathematical dependencies.
It uses only exact Python integers, Fraction and `tools.Checker`, writes
no files and has no cached-success or private-input dependency. All
obligations remain active with `python -O`; `--quick` does not reduce
this section. It normally takes seconds to a minute.

Checked scope: All 583 rational constant orbits from their formulas, every entry word and affine coefficient, the complete 38-form table, native macro calibrations, and the finite constants in the clock-bound proof.

The proof carries every infinite quantifier. These author checks confer
no independent tier, convergence verdict or complete-coverage claim.
