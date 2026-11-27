---
name: research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence
desc: "Exact convergence signatures, full ordinary provenance, literal rung seed, price bounds and guarded unbounded-macro calibrations."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:51:37Z
---

# research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence

[[research/models_computation/relational_induction/original_price_clauses/phase_completion/_index|..]]

[[research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence/main.py
```

Default and `--quick` have identical coverage and normally take seconds.
The standalone entry point uses exact integers and fractions and
`tools.Checker`; failures survive `python -O`. It writes no files.
The sole retained data asset is `assets/rung25.json`, whose literal
source and head words define the finite seed. The checker verifies
their complete affine identity and native guard, independently of any
search that selected them.

The finite certificate checks reconstruct the original from its full
native word, its exact top bit and shared-prefix difference, every
first-hit signature in L8275, and the repaired descent clock. The
signature criterion is also tested on both positive and negative
small cases; its proof establishes the unlimited-word assertion.

For L8276 the checker verifies the full price bounds, the seed's
ordinary e=64 calibration, and CRT originals at e=28,29,64,238,1024.
The e=28 case includes the zero-length head macro. An exact prefix
minimum proves the stated source expansion threshold together with
the proof's monotonicity argument. The infinite native progressions
and arbitrary exponent range are supplied by the proof, not by these
calibrations. The true top-bit controls for 3x-1 and 5x+1 are retained.

No independent review, whole-calculus coverage, B2 bound, ordinary
block exclusion or global decreasing trace is certified here.
