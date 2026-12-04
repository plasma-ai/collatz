---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence
desc: "Exact primitive-coordinate, native-source, paired-column and Newton transport checks."
tags: []
sources: []
created: 2026-10-30T01:53:42Z
updated: 2026-12-04T04:00:12Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence/main.py|main.py]]: ...

***

The default check uses exact integer and rational arithmetic with python-flint. It reads the exact period inputs in `assets/` and reconstructs the full words, primitive indices and native originals. It checks15 cyclic periods,40 paired-column families and870 pulse identities,29 clock inputs including dense primitive solves at m58 and391,18 ordinary coprime native controls,6 complementary period words with retained saturated bases,27369 negative originals through order ten,128 local order-sixteen signatures, and the retained height-one ternary family with a determinant-two minor.

The scripts do not write success output into the corpus. The mathematical proofs establish the infinite families; these finite checks do not imply a universal source supplier. `--quick` omits the negative-source census, truncates the pulse grid to90 identities, and omits large periods. Full runtime is expected to be under two minutes on a workstation, using one thread and within4 GiB.

From the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence/main.py
```

The exact input periods were constructed by the symbolic cyclic, complementary and clock formulas in the owning arguments. They are inputs to the checker, not cached success records. Primitive inverse matrices are recomputed rather than retained.

`assets/README.md` and `util/README.md` describe the files in those
folders.
