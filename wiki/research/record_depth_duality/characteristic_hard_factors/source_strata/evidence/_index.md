---
name: research/record_depth_duality/characteristic_hard_factors/source_strata/evidence
desc: "Recompute finite native survivor sets, first/last correction slices and the held close-pair controls; optional solver probes remain inconclusive."
tags: []
sources: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# research/record_depth_duality/characteristic_hard_factors/source_strata/evidence

[[research/record_depth_duality/characteristic_hard_factors/source_strata/_index|..]]

[[research/record_depth_duality/characteristic_hard_factors/source_strata/evidence/main.py|main.py]]: ...

[[research/record_depth_duality/characteristic_hard_factors/source_strata/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/record_depth_duality/characteristic_hard_factors/source_strata/evidence/main.py
~~~

The entry point recomputes signed class equivalence on every word through
length six, 642 first and 1,404 paired correction slices, the exact bounded
survivor counts through $2^{36}$, all five length-53 source/image failures,
and close-pair constructions on 141 words and the five characteristic scales.
The full check normally takes under one minute, on one thread within 4 GiB.
Python integers and exact rationals are used; the NumPy enumerator has
explicit guards ensuring every int64 operation is exact. Dependencies are
the repository's NumPy, python-flint and Z3. All guards remain active under
Python optimization. The optional quick flag retains all checks.

The accepted input assets/finite_survivors.json contains exact bounded
counts and survivor witnesses. The checker recomputes them; cached success
is never an input. The signed, boundary and close-pair constructions are
generated from their written definitions.

The optional produce.py accepts --mode small, core or boundary and writes
only to ignored output/. It reruns exact lattice-box queries, with source
and sign qualifiers recorded per result. Large UNKNOWN results establish
no exclusion. There is no claim of uniform hard-factor growth or
arbitrary-path coverage.
