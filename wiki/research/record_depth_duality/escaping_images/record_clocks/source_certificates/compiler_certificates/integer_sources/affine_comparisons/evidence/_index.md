---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence
desc: "Exact native Hankel, affine-price, local-rule and bounded-carry checks, with ordinary source witnesses and output guards retained."
tags: []
sources: []
created: 2026-10-30T08:05:35Z
updated: 2026-10-30T08:05:35Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/affine_comparisons/evidence/main.py
~~~

The full check takes under one minute, on one thread within 4 GiB.
It uses exact Python integers/rationals and the repository's SymPy.
The optional quick flag retains all checks; every obligation remains
active under Python optimization.

Coverage includes native odd-Hankel prefixes at orders 1 through 32;
the three longer finite determinant fixtures; source 56's rank-two
affine image and its failed affordability bills; all 65,812 local truth
tables through width four; all 1,259 reduced bounded-carry graphs with
denominator at most 64; 320 guarded ordinary edges; 29 finite
lookahead paths; both denominator-17 source examples; and the literal
record and control-cycle fixtures.

The accepted assets/native_witnesses.json contains exact source roots,
digits and carries from finite CRT constructions and the source-56
affine arithmetic. The checker reconstructs the required certificates
and replays every native guard. It never reads a cached success summary.

Parameterized conclusions use the accompanying mathematical proofs.
The graph census does not classify larger denominators, the finite
prefixes do not select an infinite ordinary source, and the comparisons
do not prove source coverage or Collatz boundedness.
