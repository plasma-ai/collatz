---
name: theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner
desc: "A global rational intertwiner of forward prime-multiplier word maps is a centered monomial, with proportional clocks."
tags: []
sources: []
id: L9102
statement: |
  Let F(x)=r*x+a and G(x)=r'*x+a' be forward word maps of positive
  lengths, with r=m^K/2^A and r'=m'^K'/2^A', where m,m' are odd primes
  and A,A',K,K' are positive integers. A nonconstant rational function H
  over a characteristic-zero field contained in C satisfying H(F(x))=G(H(x))
  identically has the form H(x)=p'+c*(x-p)^e, with e a nonzero integer,
  c nonzero and p,p' the respective fixed points, and r'=r^e.
  If m=m', then e>0 and (K',A')=e*(K,A), so H is a polynomial.
  If m and m' are distinct, no such H exists. This classifies global rational
  identities only, not source-residue functions or identities at selected states.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:26:18Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner/_proof|_proof]]: Proof and exact scope of L9102.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
retained exact evidence establish the stated scope at author standing.
No independent verification or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/residue_transfers/_index|residue-transfer sketch]]
explains how this result changes the cyclic selection problem and what
remains missing.

## How to verify

Read the proof and the
[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/_index|exact evidence domains]].
From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/main.py

The finite replay is not a universal cycle selector or an independent review.

## Roadmap

The proposition is closed at author standing; its role toward L526 remains
conditional on the open ordinary cyclic source construction.
