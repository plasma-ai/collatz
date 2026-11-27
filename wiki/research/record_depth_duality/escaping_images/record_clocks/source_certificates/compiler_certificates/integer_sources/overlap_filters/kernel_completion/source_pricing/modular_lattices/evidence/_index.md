---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence
desc: "Exact register, strict-dual, dilation and unchanged-source certificates for modular lattice obstructions."
tags: []
sources: []
created: 2026-10-30T04:59:36Z
updated: 2026-10-30T05:31:31Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py
```

The full check takes under one minute on a workstation, one thread and
within4 GiB. It uses exact Python integers and rationals, python-flint
for the small full-digit controls, and the shared Checker. The quick
flag retains full coverage. Failed checks exit nonzero under ordinary
Python and python -O.

The retained asset contains the degree-12 register parameters, its exact
894-bit phase window, the 298-coordinate strict dual, and two signed
596-coordinate kernel filters. The first supplies the source charge;
the second checks a rank-two affine-image repair. The dual was discovered
by linear optimization and converted to small integers; the filters were
discovered by integer-kernel reduction. Neither discovery method is a
premise: main.py checks every required integer equality and inequality.

The checked clauses are:

- The register cycle visits all4095 nonzero states, and the exact phase,
  dual minimum7, dual height17564, filter height42 and l1 norm2519 agree.
- Weighted Boolean transitions modulo8,8,64,8 hold on every nonzero
  state at (d,h)=(7,1),(8,1),(9,2),(12,1), respectively. All cyclic
  autocorrelations are checked in these fixtures.
- The matrix dilation identity holds at L2 and L3, with the same lifted
  filter. Exact source guards, affine corrections and nonzero divisible
  entrances hold at L1,L2,L3. The source-domination threshold58 is checked
  by integer powers, including failure of that sufficient test at57.
- Near-period autocorrelation filters pay exact original-source charges
  at phases0 and p-1 for d3,d7,d8,d9. The candidate interval is tested at
  every phase; d3 retains the excluded equality-boundary countercontrol.
- The positive rational period estimate v=1 does not satisfy ordinary
  integrality and falls below the exact positive-filter charge in the
  eight retained phase tests. Full-digit sources1 and137 keep positive
  affine roots for their affordable filters. The binary fixture's two
  filters have a nonzero affine-image determinant, whereas the full-digit
  controls' affordable filters have rank-one image and the actual root.

The infinite modular and dilation conclusions require the proofs of
L11901 and L11902; a finite computation alone does not establish them.
The additional exact native-state checks for L11903-L11905 are:

- Removing8x-9 from a period-five kernel reduces the l1 norm34 to2,
  preserves every required row and adds one zero row. The geometric
  tail and norm-priced zero bound are checked on a formal rational
  continuation from1927, without treating it as an eternal integer source.
- The cubic direct zero entrance at ordinary1927 has a two-vertex
  terminating graph. A zero periodic graph is certified, a capped graph
  is not, and the uninformative8x-9 graph has eight branching vertices.
  Source64 has two valid initial guards and then no valid binary guard,
  although that uninformative graph continues.
- Five coefficient-masking examples check the valuation price; an odd
  final coefficient exposes the first newly appended invalid guard.
  Full-digit sources1 and137 pass100 exact native-state updates and
  remain uncertified by the graph exploration.
- The period transport is checked at every phase of three register
  fixtures, together with the original-source l1-times-maximum bound.
  The rational base inequality729/262144<1/162 and the factor81/512
  check the parameterized near-period price argument.

No universal source coverage, E9 exclusion or L529 result is tested.
