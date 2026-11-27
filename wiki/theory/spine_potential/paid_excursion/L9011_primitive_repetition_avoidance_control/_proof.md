---
name: theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control/_proof
desc: "Proof of L9011."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control/_proof

***

Take the code provided by
[[theory/spine_potential/paid_excursion/L8998_computable_repetition_price_avoidance/_index|L8998's all-offset avoiding construction]].
Its blocks 1101 and 1110 are PQ and QP. Both P and Q satisfy
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|the primitive inequalities]]. Replacing the computable
binary choices by these pairs preserves the same native 2-adic code
and its multiplier (27/16)^j at the four-bit boundaries.

Let a,r,s describe a repeated primitive prefix. Its first-copy bit
length A is at most 2(a+r)+1 because every complete pair PQ or QP
has four bits, and an unmatched letter changes the length by at most
one. If b is the bit length of V, then b>=r. L8998 gives

    6(s-1)b<A<=2(a+r)+1.

Since t=(s-1)r<=(s-1)b and a+r=N-t, this implies
6t<2(N-t)+1, hence 8t<2N+1. The primitive code cannot be
eventually periodic, since that would make its concatenated bit code
eventually periodic, contrary to L8998.

First-copy bit lengths below 768 admit only finitely many possible
prefix/period pairs. Nonperiodicity bounds their repeat counts. Thus
the code has no repeated suffixes with t/N above a fixed value
greater than 1/4 at arbitrarily large N. In particular, it defeats a
symbolic inference forcing t/N>log_3(3/2), since (3/2)^4>3.
This does not defeat an ordinary-positive-source arithmetic argument.
