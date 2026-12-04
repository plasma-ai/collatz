---
name: theory/models_computation/L10949_coupled_reader_bank_separators/evidence
desc: "Exact integer replay of the stated finite obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10949_coupled_reader_bank_separators/evidence

[[theory/models_computation/L10949_coupled_reader_bank_separators/_index|..]]

[[theory/models_computation/L10949_coupled_reader_bank_separators/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence/main.py
```

The six replay legs check the original F1 dual and explicit escape, the augmented A dual, the complete P and E column lists, and every B return with all its intermediate guards, and the complete 29484-choice coupled-clock first test. Inputs are the JSON files in assets/ and L9501/evidence/assets/branching_cores.json. Discovery bases and solver logs are not inputs. Runtime is typically under a few minutes; all column prices are recomputed.

The default check is complete for the specified finite subject; `--quick`
does not reduce it. Arithmetic uses Python integers and exact fractions.
The shared Checker records helper failures, including under `python -O`.
Outputs are disposable and written only under `output/`. No optimizer,
private workspace, cached success, or source-paper file is needed.
The mathematical reduction and unbounded statements are proved on the owning
page, not inferred from a finite test. These are author checks, not an
independent verification record.
