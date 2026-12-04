---
name: theory/models_computation/L10948_quasipolynomial_return_obstruction/evidence
desc: "Exact integer replay of the stated finite obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10948_quasipolynomial_return_obstruction/evidence

[[theory/models_computation/L10948_quasipolynomial_return_obstruction/_index|..]]

[[theory/models_computation/L10948_quasipolynomial_return_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10948_quasipolynomial_return_obstruction/evidence/main.py
```

The pure-integer helper constructs and follows all 28 finite ordinary paths, including every native block. It uses the literal guard helper beside L10949. Runtime is seconds. The general-modulus argument is the proof, not the finite examples.

The default check is complete for the specified finite subject; `--quick`
does not reduce it. Arithmetic uses Python integers and exact fractions.
The shared Checker records helper failures, including under `python -O`.
Outputs are disposable and written only under `output/`. No optimizer,
private workspace, cached success, or source-paper file is needed.
The mathematical reduction and unbounded statements are proved on the owning
page, not inferred from a finite test. These are author checks, not an
independent verification record.
