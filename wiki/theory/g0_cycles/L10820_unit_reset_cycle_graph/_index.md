---
name: theory/g0_cycles/L10820_unit_reset_cycle_graph
desc: "Dyadic source bands give a finite unit-reset graph containing every available native cycle at some scale, with an exact strict-minimum flow criterion."
tags: []
sources: []
id: L10820
statement: |
  Let c be positive odd and x_i an actual positive odd cyclic source
  for 3x+c, with every x_i>c, positive exponents e_i, length K and
  total A. For any J>=0 put s=2^J and retain vertices (i,U) with
  U integer, s*x_i<=U<2s*x_i, h=v2(U), y=U/2^h>c. Compute
  a=v2(3y+c) and y'=(3y+c)/2^a. Keep an edge precisely when
  c<y'<2s*x_(i+1), choosing the unique representative U'=2^h' y'
  in the next band. Then nu=h+a-e_i-h' belongs to {-1,0,1} and
  2^(e_i+nu)U'=3U+c2^h. Each graph cycle gives an actual native
  cycle wholly above c, of presented length lK and total lA+sum nu.
  Every finite native cycle wholly above c is represented for some J
  after repeating source and target to a common odd length. If m=min x_i,
  a graph cycle with represented minimum below m exists exactly when a
  nonnegative circulation has positive mass on vertices with y<m,
  equivalently when no nonnegative integer escape potential satisfies
  Phi(v)-Phi(Fv)=1_(y<m), with exit potential zero. At c=1 such a
  cycle contradicts a globally least nontrivial ordinary minimum.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T04:09:58Z
---

# theory/g0_cycles/L10820_unit_reset_cycle_graph

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10820_unit_reset_cycle_graph/_proof|_proof]]: Dyadic source bands give a finite unit-reset graph containing every available native cycle at some scale, with an exact strict-minimum flow criterion.

***

**Standing.** Author-recorded proof, tier 0.
No independent review or formal verification is asserted.

**Scope.** The graph is a representation and conditional minimum-descent tool. Its language completeness and escape-potential dual do not force a new cycle. The strict ordinary flow supplier remains target-equivalent and open.

The [_proof.md](_proof.md) gives the complete argument.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/_index|integer-return sketch]] explains its role in
cycle exclusion and preserves the unresolved ordinary-source supplier.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py
```

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|exact replay]] states its finite coverage,
retained inputs and limitations. The general deductions are in the written
argument, not inferred from a passing sample.

## Roadmap

The stated theorem is complete at author standing.
The ordinary strict-return supplier remains open; this result supplies
neither a nontrivial ordinary cycle nor its exclusion.
