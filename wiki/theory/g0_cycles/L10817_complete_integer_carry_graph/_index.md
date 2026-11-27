---
name: theory/g0_cycles/L10817_complete_integer_carry_graph
desc: "Positive same-count native cycles have canonical integer carry representatives in a finite deterministic source-clock graph."
tags: []
sources: []
id: L10817
statement: |
  Let c be a positive odd integer and e=(e_0,...,e_(K-1)) a positive
  integer word with total A, D=2^A-3^K>0, and actual positive odd integer
  cyclic source x satisfying 2^e_i x_(i+1)=3x_i+c. Put b=A-K and
  V_i={U in Z: x_i<=U<=2^b x_i, v2(U)<=b}. Retain the edge
  U -> (3U+c2^v2(U))/2^e_i exactly when its successor is an integer
  in V_(i+1), cyclically. Each one-lap closed path gives a positive
  odd integer 3x+c cycle with K letters and total A. Conversely every
  indexed positive word f of those counts whose native cyclic solution
  is integral has a unique representative with minimum valuation zero
  in this graph. Without that normalization it can have height translates.
  Every vertex has at most one successor. At c=1 the canonical paths
  can be written U_i=x_i+k_i with 0<=k_i<=(2^b-1)x_i and
  2^e_i k_(i+1)=3k_i-1+2^h_i, h_i=v2(U_i).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:54:00Z
updated: 2026-10-29T04:09:58Z
---

# theory/g0_cycles/L10817_complete_integer_carry_graph

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10817_complete_integer_carry_graph/_proof|_proof]]: Positive same-count native cycles have canonical integer carry representatives in a finite deterministic source-clock graph.

***

**Standing.** Author-recorded proof, tier 0.
No independent review or formal verification is asserted.

**Scope.** The source is an actual positive odd integer cycle at its stated forcing. The result is a complete finite representation, not a strict-target existence theorem.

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
