---
name: theory/g0_cycles/L10336_repeated_block_lattice
desc: "Exact repeated-block charges retain a denominator factor; endpoint congruences, not coarse charge integrality alone, recover the integer lattice."
tags: []
sources: []
id: L10336
statement: |
  Let m>=3 and c be odd integers, and let pi be a nonempty positive
  exponent word with length l, sum f and affine map (A*x+c*N)/B,
  where A=m^l, B=2^f, N>0 and Q=A-B. Suppose pi^j, j>=1, joins
  odd rational endpoints x=p/q and z=p'/q with odd reduced numerators,
  q>0 odd and gcd(q,m)=1. Then k=(Q*x+c*N)/(2*B^j) has reduced
  denominator q/gcd(q,Q), and x=(2*B^j*k-c*N)/Q,
  z=(2*A^j*k-c*N)/Q. If k is an integer, x and z are odd integers
  if and only if 2*B^j*k=c*N modulo abs(Q). For a partition of a
  closed rational word into such blocks, all charges are integral iff
  q divides every Q_i. In particular coarse charge integrality alone
  does not imply integer endpoints.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:40:27Z
---

# theory/g0_cycles/L10336_repeated_block_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10336_repeated_block_lattice/_proof|_proof]]: Exact repeated-block charges retain a denominator factor; endpoint congruences, not coarse charge integrality alone, recover the integer lattice.

***

**Standing.** Proof recorded at author tier 0. No independent verification
or formal verification is claimed.

[[theory/g0_cycles/L10336_repeated_block_lattice/_proof|The argument]] supplies the exact hypotheses, derivation
and limitations.

## Roadmap

An integer-sensitive cut must retain the endpoint congruence as well as
the signed charges. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|coupled source construction]]
records the open step from integer membership to strict exclusion.
There is no dependency on an unproved cycle assertion.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/_index|shared exact evidence]] states the default-full
command, explicit inputs, complete finite domains and compression arguments.
Finite checks do not replace the symbolic proofs or establish the open
ordinary-cycle assertions.
