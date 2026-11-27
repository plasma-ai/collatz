---
name: theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/evidence
desc: "Exact retained checks for L8272, with infinite scope supplied by its proof."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/evidence

[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|..]]

[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/evidence/main.py
```

The entry point dispatches the `ladder` section of the
[[research/models_computation/relational_induction/original_price_clauses/evidence/_index|shared deterministic evidence suite]],
whose specification defines inputs, limits and mathematical dependencies.
It uses only exact Python integers, Fraction and `tools.Checker`, writes
no files and has no cached-success or private-input dependency. All
obligations remain active with `python -O`; `--quick` does not reduce
this section. It normally takes seconds to a minute.

Checked scope: The full r=53 terminal congruence, original price inequalities, exact 49-letter words and exponent refinement; the whole L8268 closure and restricted failed repairs are checked alongside them.

The proof carries every infinite quantifier. These author checks confer
no independent tier, convergence verdict or complete-coverage claim.
