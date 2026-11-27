---
name: theory/models_computation/L13124_source_priced_paired_blocks
desc: "Repeated binary blocks give guarded native contractions with explicit odd factors, source-sized scales and starts at most 24."
tags: []
sources: []
id: L13124
statement: |
  Fix j>=1 and put b=8^j, a=9^j, u=a-b, v=a+b. Let an ordinary
  positive native input obey 8g_(t+1)=9g_t+e_t with binary e_t, and
  let its word from a specified start be tiled by U U, |U|=j.
  Replacing each tile by U complement(U), with initial
  A=(u g-b)/v a positive integer, gives a positive ordinary native
  output through every complete input tile. At tile boundaries
  v a_t=u g_t-b; every intermediate carry c_t=v a_t-u g_t lies
  in [-v,u]. Initial integrality is equivalent to v dividing 2g+1;
  writing 2g+1=vK gives 2A+1=uK with K a positive odd integer.
  If g=g_s belongs to an unchanged original G>0 and 0<A<G, then
  9^j-8^j<=2G-1 and u(9/8)^s<=v-9^j/G<v, hence s<=24.
  An infinite tiled input therefore produces an eternal cheaper
  ordinary output under these guards. Universal occurrence of such
  a guarded, originally affordable tiling is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# theory/models_computation/L13124_source_priced_paired_blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13124_source_priced_paired_blocks/_proof|_proof]]: The full tile identities propagate every output guard and yield exact residue, scale and original-time price cuts.

***

**Standing.** Author-recorded proof, tier 0. There is no independent
verification or Lean proof. The [complete argument](_proof.md) establishes
only the stated conditional construction or obstruction; E9 and Collatz
boundedness remain open.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The source-qualified sketch identifies the missing arithmetic coverage and complete continuation inputs]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/_index|The exact evidence retains the finite witnesses and recomputes their obligations]].

## How to verify

Read the statement and proof, then run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

## Roadmap

The stated result is proved at author scope. Its application to universal
native exclusion requires the separate coverage or continuation input
identified in the research sketch.
