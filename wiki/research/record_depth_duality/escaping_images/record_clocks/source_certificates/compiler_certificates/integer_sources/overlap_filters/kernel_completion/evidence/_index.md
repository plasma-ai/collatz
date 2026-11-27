---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/evidence
desc: "Exact source-cylinder, kernel, rational recurrence and exhaustive finite root checks for the completion construction."
tags: []
sources: []
created: 2026-10-29T18:14:19Z
updated: 2026-10-29T18:23:54Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/evidence/main.py|main.py]]: ...

***

The finite evidence checks the precise domains and limitations on the
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/_index|mathematical owner]].
The conditional theorem itself has a full written proof in L11880.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/evidence/main.py
```

Expected runtime is about two minutes, single-threaded and below4GiB.
Dependencies are the prepared repository environment, python-flint and
the existing native source-census module. All arithmetic is exact.
The entry point runs every leg, writes no output, and returns nonzero on
any failure, including under Python optimization. These are author
checks and do not confer independent standing.

`assets/kernel_fixtures.json` retains source identifiers, exact words and
selected reduced bases for the100 fixed-source windows.
`assets/no000_sources.json` retains all2600 source/word pairs; the entry
point regenerates the complete finite census before checking them.
`assets/census_pricing.json` records exact target counts and calibration
values that are recomputed. The two binary-root assets specify all
finite census counts; all words in their scopes are re-enumerated.
`assets/stitching_tests.json` keeps the rational recurrences, their sources,
the positive rational-root witness and boundary witness.
`assets/qr_completion.json` keeps the full original source and polynomial
for the primitive QR kernel. Discovery success logs are not evidence.
