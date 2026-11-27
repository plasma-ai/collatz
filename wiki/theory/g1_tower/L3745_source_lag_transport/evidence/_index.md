---
name: theory/g1_tower/L3745_source_lag_transport/evidence
desc: Exact rational matrices and complete cyclotomic convolutions check source selectors, normalized determinant ratios and paid delayed directions.
tags: []
sources: []
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3745_source_lag_transport/evidence

[[theory/g1_tower/L3745_source_lag_transport/_index|..]]

[[theory/g1_tower/L3745_source_lag_transport/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3745_source_lag_transport/evidence/main.py`.
Default and `--quick` agree. The installed SymPy and shared tools
packages are required. The checker writes nothing. All source integers,
cuts and exact expected values are retained explicitly in `main.py`.
Allow a few seconds on one core and a 2 GiB memory ceiling.

At u=-1, direct rational matrices check the actual lag selector,
the rejected column selector, the entire new-metric solve and both
normalizing determinants for ternary, signed and quinary sources.
A rank computation checks the depth-16 defect. At a primitive cube
root, arithmetic in Z[omega] reconstructs the three finite source
graphs, performs causal division and evaluates the complete product.
Rational cyclotomic coefficients independently verify the claimed
full scalar minima by direct convolution, including every terminal.

Global present-domination for the first two deep sources is supplied
by [[theory/g1_tower/L3743_pd_return_local_cost/evidence/_index|L3743's evidence]],
not inferred from their words. The third is only a finite-word source.
No floating-point integral, all-level H1 bound, or independent proof
review is part of this evidence.
