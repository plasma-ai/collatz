---
name: theory/models_computation/L10951_complete_double_odd_product/evidence
desc: "Exact integer replay of the stated finite obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10951_complete_double_odd_product/evidence

[[theory/models_computation/L10951_complete_double_odd_product/_index|..]]

[[theory/models_computation/L10951_complete_double_odd_product/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10951_complete_double_odd_product/evidence/main.py
```

The helper reconstructs the complete finite transition graph and all terminal flushes, then checks literal outputs and residues on the specified1546 inputs. Runtime is seconds. It has no input assets and uses no sampled graph closure or inferred invariant cone.

The default check is complete for the specified finite subject; `--quick`
does not reduce it. Arithmetic uses Python integers and exact fractions.
The shared Checker records helper failures, including under `python -O`.
Outputs are disposable and written only under `output/`. No optimizer,
private workspace, cached success, or source-paper file is needed.
The mathematical reduction and unbounded statements are proved on the owning
page, not inferred from a finite test. These are author checks, not an
independent verification record.
