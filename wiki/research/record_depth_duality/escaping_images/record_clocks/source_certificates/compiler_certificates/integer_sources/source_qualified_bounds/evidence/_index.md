---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence
desc: "Exact weighted enumeration, native comparison witnesses, finite scale cuts and complete carry intervals with optimization-safe checks."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T12:47:57Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py|main.py]]: ...

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

Both default and --quick execute the full exact suite. Allow a few minutes
for the 31 weighted minima; one thread stays within 4 GiB. Python integers,
Fraction and python-flint are the only mathematical dependencies. Every
obligation uses explicit failure checks and remains active under python -O.
The 16 check groups cover all 31 fixed sources and saturated kernels;
the symbolic near-period inequality; the signed and affine native fixtures;
all 13414 positive, 4748 signed and 1708 affine endpoint comparisons at
1<=A<G<=2^16; exact least carry denominators; the complete smaller-source
counterexample and all positive originals through 2^54; four near-shift boundary cases; the source-selected cube
construction; cyclic autocorrelations and actual multipliers; exact symbolic
chain counts, repeated factors and boundary controls; paired-block identities
and all eligible finite source banks; the 65-edge integer rank certificate;
and five complete bounded-carry graphs with slopes 1/8^k, k=1,...,5.

The JSON files in assets retain exact finite witnesses from these specified
constructions. They are inputs to fresh comparison, never success receipts.
The driver recomputes each result and checks it against those witnesses;
native guards, saturation, exact enumeration and finite completeness are
checked during the recomputation. Weighted witnesses retain minimizing
vectors, sources and exact prices at every phase. Signed and affine assets
retain their entire input/output words and original roots. Carry assets
retain every interval and enclosing Farey certificate. The paired-block
asset retains all five fixed ordinary inputs, outputs, carries and eligible
original starts. The digit-rank asset is a mathematical certificate of 65
positive integer source/multiplicity pairs, found by exploratory linear
optimization. Its verifier reconstructs every native edge and all 72 exact
coordinate sums, without calling or trusting an optimizer. Symbolic and
graph assets declare the finite domains; the driver rebuilds their counts
and every graph edge rather than treating stored output as success.

The optional `produce.py` writes exploratory sliding-window spectral
estimates only to ignored output/. It is not part of main.py and supplies
no theorem premise. Every parameterized theorem relies on its displayed
proof, not these finite panels. No E9, all-source coverage, DEPTH or FAST
claim is checked here. There are no independent verification records.
