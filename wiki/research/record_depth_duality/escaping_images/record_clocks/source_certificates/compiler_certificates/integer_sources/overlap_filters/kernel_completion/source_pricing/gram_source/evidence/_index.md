---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence
desc: "Exact replay of graph certificates, native Gram identities, rotation bounds and the saturated U/V witness."
tags: []
sources: []
created: 2026-10-29T22:49:27Z
updated: 2026-10-29T22:55:03Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/gram_source/evidence/main.py
```

Full mode recomputes the 1200-by-2400 Gram and both maximal minors of the
accepted U/V word in assets/uv_witness.json, including the original source,
endpoint and failed affordability inequality. It never accepts cached success.
The expected runtime is about two minutes, one thread, below4GiB, with
python-flint from the repository environment. The asset is an exact mathematical
witness: the 300 selectors and two column lists determine the calculation;
the large integer values are recomputed.

The other clauses are the finite native projection/divisibility identities;
eleven first-defect original sources;19180 two-atom graph cases; all96
specified minority originals across643 scales; the three-atom certificate
counterexamples;9000 circular-interval matrices and360 rotation Gram cases.
The original survivor inputs are referenced by their ordinary corpus path
under the kernel_completion owner's evidence/assets/no000_sources.json.

`--quick` omits the large U/V witness and explicitly does not verify L11886.
Every mathematical guard raises on failure, including under Python
optimization; the entry point records each clause through tools.Checker.
The symbolic proofs support the all-parameter statements. This finite replay
supplies no universal source bound, E9 exclusion or independent tier.
