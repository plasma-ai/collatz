---
name: theory/g0_cycles/L2299_annular_content_gap
desc: "A six-state positive rational 3x+1 cycle has ordinary zero-sum content one but annular content five."
tags: []
sources: []
id: "L2299"
statement: "The literal primitive positive rational 3x+1 cycle with exponent word (1,2,1,3,1,3), denominator d=1319 and numerators (1405,2767,2405,4267,1765,3307) has minimum above one and normalized lowbits (2,1,2,1,2,1). Its ordinary zero-sum value ideal over Z[1/6] has minimum nonzero norm 1/1319, while the annular kernel ker(1,l) has minimum 5/1319. Hence the two ideals need not agree, even when gcd(a_i-1)=1. The example is not immune to either unrestricted family and does not refute a strict cycle selector."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2299_annular_content_gap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2299_annular_content_gap/_proof|_proof]]: A six-state positive rational 3x+1 cycle has ordinary zero-sum content one but annular content five.

***

The ordinary gcd criterion in
[[research/g0_cycles/dyadic_hole_lifting/affine_lattice|the affine-lattice reduction]]
must be kept separate from the annular content computed by
[[theory/g0_cycles/L2298_two_register_unit_descent/_index|two-register annular reduction]].
The consecutive-one hypothesis of
[[theory/g0_cycles/L2295_all_exponent_block_compression/_index|the annular correction]]
is absent in this example.

The result is author-recorded, tier 0; no independent review or Lean proof is claimed.

The full argument is in [_proof.md](_proof.md).

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py
```

The shared [[research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/_index|evidence page]] specifies each checked
clause, exact inputs and finite ranges. The replay is supplementary author
evidence; the proof supplies the stated quantifiers.

## Roadmap

Retaining ordinary pair generators repairs the mismatch of ideals, but the ordinary strict inequality Q<d remains open uniformly.
