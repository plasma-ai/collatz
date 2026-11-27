---
name: theory/g0_cycles/nonlinear_supported_generation/L9104_row_product_cycle_isolation
desc: "Row-top products isolate each positive unit-sign 3x cycle, while naturally synchronized binary quotients only cancel."
tags: []
sources: []
id: L9104
statement: |
  For T(n)=(3n+1)/2^v2(3n+1), let C and C' be positive ordinary
  cycles. If every row top 3y+1 of C' is a nonnegative integral product
  of row tops of C, then C' and C have the same primitive periodic orbit.
  The same conclusion holds for positive
  cycles of (3n-1)/2^v2(3n-1). For any odd q>1 and nonzero odd d,
  with positive nonzero n,m,k and positive row tops, the quotient
  Q=((q*n+d)*(q*m+d)/(q*k+d)-d)/q equals n*m/k if and only if n=k or m=k.
  Thus the naturally synchronized binary monomial template has only
  cancellations. Neither assertion classifies mixed quotients, endpoint
  completion or higher-arity nonlinear constructions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9104_row_product_cycle_isolation

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9104_row_product_cycle_isolation/_proof|_proof]]: The exponent-one argument for product isolation and the factored binary synchronization identity.

***

**Standing.** Proved at author-recorded tier 0. The [proof](_proof.md)
states the exact scope. No independent review or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/row_operations/_index|row-operation sketch]] explains how this result
constrains accepted cyclic generation and identifies the remaining ordinary
source supplier.

## How to verify

Read the proof. The [[research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/_index|exact evidence account]]
identifies the finite domains and native input lists. From the repository
root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/row_operations/evidence/main.py

This replay checks the retained finite witnesses, not the missing universal
cyclic-source assertion or independent standing.

## Roadmap

The stated result is closed at author standing. Its use toward an ordinary
cycle contradiction remains conditional on the open source construction.
