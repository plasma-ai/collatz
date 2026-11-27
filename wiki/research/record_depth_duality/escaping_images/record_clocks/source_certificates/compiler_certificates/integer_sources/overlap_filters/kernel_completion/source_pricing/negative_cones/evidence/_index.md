---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence
desc: "Exact finite source covers and native Newton controls through order twenty."
tags: []
sources: []
created: 2026-10-29T22:49:27Z
updated: 2026-10-29T22:55:03Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/negative_cones/evidence/main.py
```

Full mode checks the source-polynomial identity, cubic escape patterns,
47776 mixed strict-cubic cases, complete negative lifts through order eleven,
the fixed-source noncontracting Gram fixture, and the complete source cover
for every order4 through20. Orders0 through4 have no negative sources by the
symbolic bound. The finite reduction to the source box and the complete prefix
cover are in L11891's proof. All positive survivors are replayed directly;
a separate whole-word CRT enumeration reproduces the full sets through order8.

Dependencies are the repository Python environment, python-flint and a C++17
clang++ or g++. The C++ source uses signed128-bit integers with the stated
proved bounds and explicit failure checks, compiled even with NDEBUG.
The expected runtime is about one minute, one thread, below4GiB. The executable
and freshly generated result go only to ignored output/. No stored successful
output is an input to verification.

`--quick` stops the source cover at order8 and does not establish the full
range of L11891. It retains the other exact finite clauses. All Python guards
remain active under -O. The main entry point uses tools.Checker and exits
nonzero if any obligation fails. The unbounded-order induction and L11890
remain open; the evidence gives no independent tier.
