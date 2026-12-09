---
name: theory/g0_cycles/L13060_paired_digit_hulls
desc: "The paired forward and backward p-adic sets have full digit-shift hulls and no finite digit-graph presentations."
tags: []
sources: []
id: L13060
statement: |
  Let C_2 be the compact attractor in Z_2 of the maps
  16z/9, (32z-1)/27, (64z-5)/81, and C_3 the compact attractor in
  Z_3 of 9z/16, (27z+1)/32, (81z+5)/64. Let sigma_p delete the
  least significant base-p digit. Then the closure of the union of
  sigma_p^n(C_p), n>=0, is all Z_p for p=2,3. Nevertheless their
  rooted digit-prefix counts satisfy N_2(k)<=(5/4)^(k+5) and
  N_3(k)<=(3/2)^(k+3). Neither C_p is the set of infinite digit
  labels of paths from a designated vertex in a finite graph whose
  edges are labeled by single base-p digits.
status: proved
tier: 0
depends_on: [L13057]
created: 2026-10-30T08:58:42Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L13060_paired_digit_hulls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13060_paired_digit_hulls/_proof|_proof]]: Unit-power density fills both digit-shift hulls; sparse rooted prefixes then exclude every finite digit graph.

[[theory/g0_cycles/L13060_paired_digit_hulls/evidence/_index|evidence/]]: Finite complete unit-coset orbits and ordinary height charges for the rational seed construction.

***

**Standing.** Complete author-recorded elementary [proof](_proof.md)
and exact finite first tests. No independent review or formal
verification is asserted.

[[theory/g0_cycles/L13057_paired_subcritical_height/_index|L13057 identifies the paired block coordinates]].
The two attractors describe forward and backward paired admissibility
at their respective primes. Their finite alphabet of block labels
does not give a finite graph of base-prime digits.

[[research/g0_cycles/paired_input_cylinders/_index|The exact-cylinder approach seeks quantitative ordinary input prices]].
Replacing either p-adic set by its digit-shift-invariant hull loses
every digit restriction. The result rules out that specific reduction
and an exact finite digit-graph replacement. It does not rule out
finite-depth covers with growing state sets, height-dependent
estimates, or a theorem about ordinary periodic points alone.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13060_paired_digit_hulls/evidence/main.py
```

The exact first tests check complete unit cosets modulo $2^k$ through
$k=15$ and modulo $3^k$ through $k=9$, together with rational seeds
and their ordinary finite-prefix height charges. The infinite conclusion
uses the proof, not extrapolation from these tests.

## Roadmap

The stated digit-shift hull and non-finite-graph obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Constructing height-dependent or growing-state covers for ordinary periodic points in [[research/g0_cycles/paired_input_cylinders/_index|the exact-cylinder approach]] remains open.
