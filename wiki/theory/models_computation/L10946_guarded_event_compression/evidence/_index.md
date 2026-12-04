---
name: theory/models_computation/L10946_guarded_event_compression/evidence
desc: "Exact integer replay of the stated finite obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10946_guarded_event_compression/evidence

[[theory/models_computation/L10946_guarded_event_compression/_index|..]]

[[theory/models_computation/L10946_guarded_event_compression/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10946_guarded_event_compression/evidence/main.py
```

The helper reconstructs event endpoints on all 331 original edges, 18 CRT return families and the fixed regular slice. It reads the exact core from L10949/evidence/assets/product_data.json; L10949 separately validates that core against L9501. Runtime is seconds.

The default check is complete for the specified finite subject; `--quick`
does not reduce it. Arithmetic uses Python integers and exact fractions.
The shared Checker records helper failures, including under `python -O`.
Outputs are disposable and written only under `output/`. No optimizer,
private workspace, cached success, or source-paper file is needed.
The mathematical reduction and unbounded statements are proved on the owning
page, not inferred from a finite test. These are author checks, not an
independent verification record.
