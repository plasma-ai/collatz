---
name: theory/g0_cycles/L9082_rank_cell_conductor_filter
desc: "An invariant gcd with the native forcing gives a finite conductor filter for eventual cycles of bounded excess."
tags: []
sources: []
id: L9082
statement: |
  Let c be a positive odd integer prime to three, and let y be a
  positive odd seed for the odd 3x+c map. Along its orbit gcd(y,c)
  is invariant. Fix an integer E0>=1 and an excluded positive count pair (K,A).
  Let C contain all positive integer pairs (k,a) with 2^a-3^k>0,
  1<=a-k<=E0 and (k,a)!=(K,A), and put
  L=lcm_{(k,a) in C} gcd(c,2^a-3^k), H=c/L, with empty lcm one.
  The set C is finite, with k<2(a-k). If y eventually enters a cycle
  whose primitive counts belong to C, then H divides y.
  Consequently, if H divides c and a nonzero integer contrast Delta
  is not divisible by H, no integral seed c+Delta/q, for any positive
  integer q, eventually reaches a cycle in C. For the word in the
  binary_pair_word.json asset specified in Conventions, with
  (K,A,G)=(306,485,1), c=2^A-3^K and E0=179, there are 27450 cells,
  L=929 and H=c/929; no nonzero signed contrast
  Delta=sum_i a_i*(X_i-c) of radius sum_i abs(a_i)<=3 is divisible
  by H. This last conclusion is a finite exact computation, not an
  ordinary-forcing obstruction.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:33:27Z
---

# theory/g0_cycles/L9082_rank_cell_conductor_filter

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9082_rank_cell_conductor_filter/_proof|_proof]]: An invariant gcd with the native forcing gives a finite conductor filter for eventual cycles of bounded excess.

***

**Conventions.** The fixed binary word is in
`wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json`.
Its native phases are $X_i=N(w^{(i)})/G$, with the numerator and cyclic
rotation conventions of the linked complete-source sketch. The coefficient
vector in the finite clause is integral.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete argument and finite scope. No independent review or proof of L526 is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/_index|The complete-source sketch]] places this result against the two ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/_index|The shared evidence account]] gives exact inputs, full command, arithmetic, coverage and limitations. Uniform conclusions require the written proofs, not extrapolation from a finite test.

## Roadmap

The stated theorem is complete at author standing. The ordinary target selector remains open.
