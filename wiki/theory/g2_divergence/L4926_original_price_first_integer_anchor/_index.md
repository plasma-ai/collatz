---
name: theory/g2_divergence/L4926_original_price_first_integer_anchor
title: "The first integer anchor is paid by the same original"
desc: "After the guarded deep return the rational comparison clears to a positive integer with a strict original J9 price and an explicit nonresetting debit."
tags: []
sources: []
id: L4926
statement: |
  Assume L4925's original prefix U R_3 I^r R_d, d>=7, and D(n)=6.
  Put q=d-2. The native rational orbit from -17/3^q first reaches
  a positive ordinary integer M_d after exactly q odd steps, at a
  clock K_d<2q^2, and M_d+1<(3/2)^q.
  It satisfies M_d+1<(n+1)/4 and J9(M_d)<J9(n)/4.
  This comparison anchor does not replace the originally paid source.
  If the actual input after the deep exit has a literal I^ell prefix
  with 3ell+1>=K_d, that same source follows the comparison clearing word.
  Writing X,Y for its input and source deep-exit coordinates, its clearing
  endpoint is M_d+1+Delta with Delta=34(X+4)/(9*2^K_d), a positive
  integer multiple of 17, and its relative deposit obeys
  0<=alpha<=(M_d+1)/Delta<=(9/34)2^K_d(M_d+1)/(X+4).
  All earlier original deposits remain in the completion product.
  No uniform exponential bound on 2^K_d(M_d+1), divergence or H2
  of the anchor or the source is asserted.
status: proved
tier: 0
depends_on: ["L4925"]
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T21:00:46Z
---

# The first integer anchor is paid by the same original

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4926_original_price_first_integer_anchor/_proof|_proof]]: After the guarded deep return the rational comparison clears to a positive integer with a strict original J9 price and an explicit nonresetting debit.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The first anchor and its payment are proved at author standing. A renewing bound for the clearing masses and the accumulated later costs is open; a small first debit does not imply a full-depth exit.
