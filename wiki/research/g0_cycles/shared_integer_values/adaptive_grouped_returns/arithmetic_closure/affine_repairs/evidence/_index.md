---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence
desc: "Exact matched-source repair checks with retained complete inputs and native controls."
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence/main.py
```

The entry point uses the shared Checker, standard Python and gmpy2, and the
retained matched-path source implementation and exact input words. Expected
runtime is below one minute and memory below four GiB. It checks the two
matched-modulus counterexamples, selected exact affine content constraints,
all canonical barycentre decodings, all16 transfer patterns, every tail cut,
every count pair in the stated box and the native controls. Algebraic claims
still require their proofs; no finite test establishes a uniform supplier.
Every failed obligation exits nonzero, including under python -O. Disposable
JSON and logs are written only to ignored output/.

`util/README.md` describes the files in `util/`.
