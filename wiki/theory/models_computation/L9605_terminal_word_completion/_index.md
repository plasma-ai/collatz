---
name: theory/models_computation/L9605_terminal_word_completion
title: "L9605: exact terminal completion of a parity word"
desc: "Prime-adic lifting constructs the smallest positive seed above one for a specified word ending at a power of two, without a uniform height bound."
tags: []
sources: []
id: L9605
statement: "Let (a,d) be (3,d) with positive odd d coprime to 3, (3,-1), or (5,1). Let an odd-start word U of length L contain k>=1 odd letters and have affine data (a^k,S,2^L). There is exactly one class of exponents t modulo (a-1)a^(k-1) satisfying 2^t=dS modulo a^k. Its least member with t>=L and 2^t>a^k+dS gives the smallest ordinary seed y>1 whose literal U path ends at a power of two: y=(2^t-dS)/a^k and endpoint c=2^(t-L). Every phase is a positive native integer. These seeds reach 1 by further halvings. No uniform height bound is asserted. For fixed U,R in L9604, if any such seed lies below the target fixed point, the smallest such seed also does, without changing that target."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:22:08Z
---

# L9605: exact terminal completion of a parity word

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9605_terminal_word_completion/_proof|_proof]]: The last odd letter makes the numerator a unit; the exact order of two gives the exponent class and its least admissible representative.

***

**Standing.** Author-recorded, tier 0, with a complete [proof](_proof.md).
This is a word-completion theorem, not a bounded-height coverage theorem.

The [[theory/models_computation/L9604_preterminal_splice_lattice/_index|splice construction]]
can use this canonical seed for each replacement word. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/evidence/_index|fixed evidence]]
checks exact completions and independently checks the lifts for all unit
residues modulo 3^k and 5^k with 1<=k<=4.

## Roadmap

The completion and minimality statement is proved. Its seed can be very
large; no source-dependent height guarantee follows.
