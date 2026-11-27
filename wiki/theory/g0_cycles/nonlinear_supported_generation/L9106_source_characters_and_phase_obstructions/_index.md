---
name: theory/g0_cycles/nonlinear_supported_generation/L9106_source_characters_and_phase_obstructions
desc: "Offset residue characters obstruct degree-one generation; private primes obstruct synchronized monomials and isolate the native M17 top group."
tags: []
sources: []
id: L9106
statement: |
  If p is an odd prime dividing d, p does not divide q, and 2 and q
  are quadratic residues modulo p, then the Legendre character of states
  coprime to p is preserved by T_(q,d). Starting from a single character
  value epsilon, accepted binary row-top quotients and endpoint completion
  preserve epsilon; a Laurent top of total degree F has character epsilon^F.
  Independently, if a K-state positive integer source has a prime dividing
  exactly one state, an integer coefficient vector of total degree one
  whose monomial is integral at every cyclic shift is a coordinate vector.
  Finally, no positive T_(3,-1) cycle distinct from the cycle at 17 can have
  every row top in that source's full integral Laurent top group.
  No assertion forces a private prime in a hypothetical ordinary cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9106_source_characters_and_phase_obstructions

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9106_source_characters_and_phase_obstructions/_proof|_proof]]: Proofs of the offset character invariant, private-prime phase restriction and complete native M17 exponent-one slice.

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
