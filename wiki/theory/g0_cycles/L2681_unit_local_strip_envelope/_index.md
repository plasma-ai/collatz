---
name: theory/g0_cycles/L2681_unit_local_strip_envelope
desc: "Ordinary unit local steps can carry an interior strip value below or above both source endpoint images."
tags: []
sources: []
id: L2681
statement: |
  For alpha>=1 define F(R)=(3R+2^v_2(R))/2^alpha on positive
  integers where the result is integral. Let H,Hnext>=1, let
  P be positive odd and Q=2^H*y for positive odd y, and suppose
  F(P) is odd and v_2(F(Q))=Hnext. If R is an integer strictly
  between P and Q with v_2(R)<=H, F(R) integral and
  v_2(F(R))<=Hnext, and all six physical odd values underlying
  P,Q,R,F(P),F(Q),F(R) exceed one, then F(R) lies between
  F(P) and F(Q), inclusive.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# theory/g0_cycles/L2681_unit_local_strip_envelope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2681_unit_local_strip_envelope/_refutation|_refutation]]: Two positive ordinary unit counterexamples defeat both sides of local source-envelope preservation.

***

The [refutation](_refutation.md) gives two literal ordinary unit examples,
violating the lower and upper envelope respectively. They are local paths,
not closed cycles; no cycle-exclusion target is refuted.

**Standing.** Author-recorded refutation, tier 0. Direct exact arithmetic
checks every hypothesis.

The shared check runs from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

## Roadmap

The local interval supplier is false. A
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/boundary_compensation|cyclic compensation argument]]
would have to handle the demonstrated escapes and the exact return seam.
