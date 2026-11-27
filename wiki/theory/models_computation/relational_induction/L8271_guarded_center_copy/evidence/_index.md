---
name: theory/models_computation/relational_induction/L8271_guarded_center_copy/evidence
desc: "Exact retained checks for L8271, with infinite scope supplied by its proof."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# theory/models_computation/relational_induction/L8271_guarded_center_copy/evidence

[[theory/models_computation/relational_induction/L8271_guarded_center_copy/_index|..]]

[[theory/models_computation/relational_induction/L8271_guarded_center_copy/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8271_guarded_center_copy/evidence/main.py
```

The entry point dispatches the `center_copy` section of the
[[research/models_computation/relational_induction/original_price_clauses/evidence/_index|shared deterministic evidence suite]],
whose specification defines inputs, limits and mathematical dependencies.
It uses only exact Python integers, Fraction and `tools.Checker`, writes
no files and has no cached-success or private-input dependency. All
obligations remain active with `python -O`; `--quick` does not reduce
this section. It normally takes seconds to a minute.

Checked scope: 28 literal copies over r=37,38,53,80; the exact V center identity; complete disjoint 3x-1 control paths and top-bit controls for both altered maps.

The proof carries every infinite quantifier. These author checks confer
no independent tier, convergence verdict or complete-coverage claim.
