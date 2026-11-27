---
name: theory/g0_cycles/L8703_ordinary_return_arithmetic
desc: "L8703: Ordinary canonical returns have forced paddings and incoming valuations, giving exact necessary conditions at a cyclic minimum."
id: L8703
statement: >-
  Put P_a^(c)(n)=[3^(a+4)(n+c)+c*2^(a+1)]/2^(a+8), for a>=0 and positive odd integers n,c. If P_a^(c)(n) is an odd integer, then a=v2(n+c)-1. With z=(n+c)/2^(a+1), this is equivalent to 3^(a+4)z+c=128 mod256, and the successor is (3^(a+4)z+c)/128, congruent to 50c mod81. If 3 does not divide c and n itself has an ordinary preceding return, then v3(n+c)=1 and v3(128P_a^(c)(n)-c)=a+5. In a closed ordinary unit return orbit every anchor is 131 mod486; the incoming padding at n is b=v3(128n-1)-5, with unique possible predecessor 3*2^(b+1)*(128n-1)/3^(b+5)-1. At a least canonical anchor, the outgoing padding is at least 3 and the incoming padding is at most 2. Consequently that anchor satisfies n=131 mod486, v2(n+1)>=4 and 5<=v3(128n-1)<=7, exactly 26 residue classes modulo 16*3^8.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:49:17Z
---

# theory/g0_cycles/L8703_ordinary_return_arithmetic

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8703_ordinary_return_arithmetic/_proof|_proof]]: The two-adic and three-adic valuations determine the only possible forward padding and backward edge.

***

The [proof](_proof.md) keeps the full forcing in the canonical return.
Its unit specialization constrains one actual ordinary trajectory and
its actual incoming edge. It does not assert that all positive Collatz
cycles have this return grammar or that the partial return map terminates.

**Standing.** Author-recorded, tier 0. No independent review is claimed.

## How to verify

Read the valuation argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact return replay]].
The integer witnesses are replayed through every physical row on both
sheets, and changed-forcing cycles remain valid controls.

## Roadmap

The identities and necessary minimum conditions are proved. The
[[theory/g0_cycles/L8705_minimum_return_survival/_index|uniform survival exclusion]]
remains open; the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/integer_returns|residue construction]]
gives finite tests rather than its missing all-depth bound.
