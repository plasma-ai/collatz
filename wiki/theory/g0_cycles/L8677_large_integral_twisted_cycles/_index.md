---
name: theory/g0_cycles/L8677_large_integral_twisted_cycles
desc: "L8677: Primitive positive rational unit cycles with integral oriented differences and variable separations have unbounded minimum."
id: L8677
statement: >-
  There are primitive positive rational solutions of the literal unit
  rows 3x_i+1=2^{e_i}x_(i+1), with gcd(K,E)=2 and minimum tending to
  infinity, whose actual opposite-phase matching admits an oriented
  half traversal using only states (t,z)=(1,-1),(4,-1),(3,3),
  where Y=2^t X-z. Each z is an integer. Every edge has positive
  physical exponents, and the oriented half traversal exchanges the
  two actual sheets an odd number of times. Thus integral twisted
  differences, legal critical flips and arbitrarily large source
  minimum do not exclude positive rational unit cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:49:59Z
---

# theory/g0_cycles/L8677_large_integral_twisted_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8677_large_integral_twisted_cycles/_proof|_proof]]: Primitive positive rational unit cycles with integral oriented differences and variable separations have unbounded minimum.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|return-decoder sketch]] explains its role in literal period descent.

**Standing.** Author-recorded, tier 0. No independent review or proof of L526
is asserted. The uniform source and decoder suppliers remain open.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/_index|exact return, word and
control evidence]] from the repository root. The default command includes the
complete finite obstructions; the reduced mode does not check L8682.

## Roadmap

The stated conditional result or obstruction is complete at author standing.
The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|whole-target coverage and compatibility gaps]] are separate
obligations, not consequences of this result.
