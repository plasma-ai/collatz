---
name: theory/models_computation/L10950_arithmetic_product_finite_payers/evidence
desc: "Exact integer replay of the stated finite obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10950_arithmetic_product_finite_payers/evidence

[[theory/models_computation/L10950_arithmetic_product_finite_payers/_index|..]]

[[theory/models_computation/L10950_arithmetic_product_finite_payers/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10950_arithmetic_product_finite_payers/evidence/main.py
```

Three helpers check the 66-feature isolated-flip witness and its failed ordinary-clock repair, then recompute both arithmetic-product natural payers from the retained weights, replay all original and fresh paths, check incompatible scalar-clock bounds, the eight-odd chain, every original GE block, and all four complete native cycles. The return helper uses a separate three-coordinate matrix recurrence. Runtime is seconds to a minute. The precise source lists and coefficients, not numeric solver output, are the witnesses.

The default check is complete for the specified finite subject; `--quick`
does not reduce it. Arithmetic uses Python integers and exact fractions.
The shared Checker records helper failures, including under `python -O`.
Outputs are disposable and written only under `output/`. No optimizer,
private workspace, cached success, or source-paper file is needed.
The mathematical reduction and unbounded statements are proved on the owning
page, not inferred from a finite test. These are author checks, not an
independent verification record.
