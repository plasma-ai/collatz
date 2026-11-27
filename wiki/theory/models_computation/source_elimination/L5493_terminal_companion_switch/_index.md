---
name: theory/models_computation/source_elimination/L5493_terminal_companion_switch
desc: "An integral carry-43 family outlives its terminating companion without rank payment; a smaller-rank ternary companion gives a guarded early merger."
tags: []
sources: []
id: L5493
statement: "Put B=5147983394940318+18530201888518410*j for any integer j>=0, A=2B/3+3, K=(2^(B+19)-117065)/3^32, n=2^36 K-5, p=(2^(B+14)-4729)/729 and R=n+1. These are positive integers, rho(n)=R, rho(p)=(2^(B+15)-8000)/2187<R, and the shortcut orbit of p first reaches 1 at B+14. The source reaches 3^A-7 at clock B+55 with no rank decrease below R at any earlier clock or at that clock. The odd companion m=2*3^(A-1)-1 has rho(m)=2^A<rho(p), and at clocks B+57 and 2 the odd source and m values satisfy X=2Z+3. If j=5 modulo 16, then the literal merger T^(B+62)(n)=T^8(m)=(3^(A+2)+13)/128 occurs, and every source value through that meeting has rank at least R. Here rho is the canonical rank defined in the proof."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T07:00:00Z
updated: 2026-10-27T15:07:13Z
---

# theory/models_computation/source_elimination/L5493_terminal_companion_switch

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_proof|_proof]]: Compressed integral sources, exact negative-offset cycling, original-rank inequalities, and a seven/eight-step merger after a terminating companion.

***

The [proof](_proof.md) is author-recorded. The exponent formula is an
exact finite description of positive integers, not an infinite adic
input. The argument uses modular exponentiation and symbolic word
identities; it does not materialize the enormous integers.

The [terminal-switch analysis](../../../../research/models_computation/recursive_source_guards/_terminal_switch.md)
places the result in the original-source cover and retains the
complementary successor guards. The
[evidence](../../../../research/models_computation/recursive_source_guards/evidence/_index.md)
checks the compressed congruences, local recurrence and merger identity.

## Roadmap

[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|An earlier-phase merger covers the entire original family at clocks 58/7]]
under the original rank induction H(R), before ordinary source rank
payment. The later ternary companion is not asserted to dominate at
every checkpoint, and its local successor selector remains unproved;
that selector is unnecessary for these original labels. General
fixed-source coverage remains open.
